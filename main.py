from contextlib import nullcontext
from functools import partial
from pathlib import Path
import json
import pandas as pd
from psychopy import core
from psyflow import (BlockUnit,StimBank,StimUnit,SubInfo,TaskSettings,context_from_config,
    initialize_exp,initialize_triggers,load_config,parse_task_run_options,runtime_context)
from src.run_trial import run_trial
from src.utils import make_schedule,reserve_exposure,summarize

MODES=('human','qa','sim')
DEFAULT_CONFIG_BY_MODE={'human':'config/config.yaml','qa':'config/config_qa.yaml','sim':'config/config_scripted_sim.yaml'}

def run(options):
    root=Path(__file__).resolve().parent;cfg=load_config(str(options.config_path))
    ctx=context_from_config(task_dir=root,config=cfg,mode=options.mode) if options.mode in ('qa','sim') else None
    with runtime_context(ctx) if ctx else nullcontext():
        subject={'subject_id':136,'prior_exposure':'yes'} if ctx else SubInfo(cfg['subform_config']).collect()
        settings=TaskSettings.from_dict(cfg['task_config']);settings.add_subinfo(subject)
        settings.run_mode = options.mode
        settings.diagnostic = bool(ctx) or bool(settings.diagnostic)
        if not ctx and ('qa' in cfg['raw'] or 'sim' in cfg['raw'] or settings.diagnostic):
            raise ValueError('Human sessions require the research configuration')
        if ctx:
            ctx.output_dir.mkdir(parents=True,exist_ok=True)
            settings.res_file=str(ctx.output_dir/('qa_trace.csv' if options.mode=='qa' else 'sim_trace.csv'))
            settings.log_file=str(ctx.output_dir/'psychopy.log');settings.json_file=str(ctx.output_dir/'settings.json')
        labels = make_schedule(settings)
        settings.schedule_seed = int(settings.overall_seed) + int(settings.subject_id)
        settings.assigned_conditions = labels
        settings.triggers = cfg['trigger_config']
        trigger_runtime=initialize_triggers(mock=True) if ctx else initialize_triggers(cfg)
        win,kb=initialize_exp(settings)
        try:
            if win.size[0]<960 or win.size[1]<640:raise ValueError('Display must be at least960x640; stimuli are not silently scaled.')
            stim_bank=StimBank(win,cfg['stim_config']).preload_all()
            settings.exposure=reserve_exposure(root,subject['subject_id'],subject['prior_exposure'],settings.diagnostic)
            settings.save_to_json();rows=[];trigger_runtime.send(settings.triggers['experiment_start'])
            for block_idx,instruction in enumerate(['instruction','divided_instruction','full_instruction']):
                StimUnit(instruction,win,kb,runtime=trigger_runtime).add_stim(stim_bank.get(instruction)).wait_and_continue(keys=[settings.continue_key])
                plan=labels[block_idx*3:block_idx*3+3];block_id=f'block_{block_idx+1}'
                block=BlockUnit(block_id=block_id,block_idx=block_idx,settings=settings,window=win,keyboard=kb,n_trials=3)
                block.generate_conditions(condition_labels=plan,order='sequential')
                block.run_trial(partial(run_trial,stim_bank=stim_bank,trigger_runtime=trigger_runtime,block_id=block_id,block_idx=block_idx));block.to_dict(rows)
                pd.DataFrame(rows).to_csv(settings.res_file,index=False)
            Path(settings.res_file).with_suffix('.summary.json').write_text(json.dumps(summarize(rows),ensure_ascii=False,indent=2),encoding='utf8')
            StimUnit('good_bye',win,kb,runtime=trigger_runtime).add_stim(stim_bank.get('good_bye')).wait_and_continue(keys=[settings.continue_key])
            trigger_runtime.send(settings.triggers['experiment_end'])
        finally:trigger_runtime.close();win.close()
    core.quit()

def main():
    run(parse_task_run_options(task_root=Path(__file__).resolve().parent,description='Line Length Judgment Task',default_config_by_mode=DEFAULT_CONFIG_BY_MODE,modes=MODES))

if __name__=='__main__':main()
