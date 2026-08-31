"""Run only with the shared GUI lease. Synthetic keys, real StimUnit/PsychoPy windows."""
import sys,os,json,tempfile
from pathlib import Path
from types import SimpleNamespace
from unittest.mock import patch
ROOT=Path(__file__).resolve().parents[1];sys.path.insert(0,str(ROOT));os.chdir(ROOT)
from psyflow import TaskSettings,StimBank,initialize_exp,initialize_triggers,load_config,context_from_config,runtime_context
from psyflow.sim.contracts import Action
from src.run_trial import run_trial
from src.utils import decode,make_schedule,reserve_exposure
import main

out=ROOT/'validation';active={'case':'correct'}
class Responder:
    def act(self,obs):
        f=obs.task_factors;phase=obs.phase;case=active['case']
        key=('f' if f['horizontal_px']>f['vertical_px'] else 'j') if phase=='cross_report' else '1' if phase in ('awareness','identification') else str(f['quadrant'])
        if case=='unaware_guess' and phase=='awareness':key='2'
        if case=='wrong':key='2' if phase=='identification' else str(f['quadrant']%4+1) if phase=='localization' else 'j' if key=='f' else 'f' if phase=='cross_report' else key
        if case=='omitted_awareness' and phase=='awareness':return Action(key=None,rt_s=None)
        return Action(key=key,rt_s=.15)
    def start_session(self,*args):pass
    def end_session(self):pass
    def on_feedback(self,*args):pass

def semantic():
    cfg=load_config(str(ROOT/'config/config_qa.yaml'));cfg['raw']['qa']['output_dir']='outputs/native_semantic';ctx=context_from_config(task_dir=ROOT,config=cfg,mode='qa');ctx.responder=Responder();rows=[]
    with runtime_context(ctx):
        s=TaskSettings.from_dict(cfg['task_config']);s.add_subinfo({'subject_id':136,'prior_exposure':'yes'});s.triggers=cfg['trigger_config'];s.exposure=reserve_exposure(ROOT,136,'yes',True)
        win,kb=initialize_exp(s);trigger=initialize_triggers(mock=True)
        try:
            bank=StimBank(win,cfg['stim_config']).preload_all();labels=make_schedule(s)
            for case,index in [('correct',2),('unaware_guess',2),('wrong',2),('omitted_awareness',2),('full_attention',8)]:
                active['case']=case;row=run_trial(win,kb,s,labels[index],bank,trigger,block_id='synthetic_canary',block_idx=0);row['case']=case;rows.append(row)
        finally:win.close();trigger.close()
    checks={'correct_primary':rows[0]['primary_correct'] is True,'correct_noticing':rows[0]['operational_noticing'] is True,'unaware_guess_not_noticing':rows[1]['operational_noticing'] is False and rows[1]['identity_correct'] is True,'wrong_primary':rows[2]['primary_correct'] is False,'wrong_probes':rows[2]['identity_correct'] is False and rows[2]['location_correct'] is False,'omitted_awareness_unknown':rows[3]['awareness_report'] is None and rows[3]['operational_noticing'] is None,'full_no_primary':'cross_report_response' not in rows[4],'all_synthetic':all(r['diagnostic'] and not r['naive_eligible'] for r in rows),'cross_duration':all(r['cross_duration']==.2 for r in rows)}
    (out/'native_semantics.json').write_text(json.dumps({'status':'PASS' if all(checks.values()) else 'FAIL','checks':checks,'rows':rows,'scope':'Actual run_trial/StimUnit/window with synthetic responder. Repeated critical cases are diagnostics, NOT repeated human IB trials. Native30s omission deadline unchanged.'},indent=2),encoding='utf8')
    assert all(checks.values()),checks

class Finished(Exception):pass
def capture(unit,**kwargs):
    cfg=load_config(str(ROOT/'config/config.yaml'));bank=StimBank(unit.win,cfg['stim_config']).preload_all()
    for name in ['instruction','cross_192_168_2','mask','cross_prompt','awareness_prompt','identification_prompt','localization_prompt','divided_instruction','full_instruction','good_bye']:
        bank.get(name).draw();unit.win.getMovieFrame(buffer='back');unit.win.saveMovieFrames(str(out/f'native_{name}.png'));unit.win.flip()
    (out/'native_human_startup.json').write_text(json.dumps({'status':'PASS','mode':'human','window_size':list(map(int,unit.win.size)),'scope':'Actual ordinary human initialization/preload/instruction; synthetic form return, exposure marker redirected to tempdir, first wait intercepted for screenshots. No real participant or OS keyboard/IME validation.'}),encoding='utf8')
    raise Finished()

def startup():
    with tempfile.TemporaryDirectory() as tmp,patch.object(main,'SubInfo') as form,patch.object(main.StimUnit,'wait_and_continue',capture),patch.object(main,'reserve_exposure',lambda root,sid,prior,diag:reserve_exposure(tmp,sid,prior,diag)):
        form.return_value.collect.return_value={'subject_id':136,'prior_exposure':'yes'}
        try:main.run(SimpleNamespace(config_path=ROOT/'config/config.yaml',mode='human'))
        except Finished:pass

if __name__=='__main__':semantic();startup();print('PASS real native semantics and ordinary human startup, synthetic identity')
