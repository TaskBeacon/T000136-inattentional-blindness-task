from psyflow import StimUnit,next_trial_id,set_trial_context
from .utils import decode,primary_score,probe_score

def run_trial(win,kb,settings,condition,stim_bank,trigger_runtime,block_id=None,block_idx=None):
    spec=decode(condition);trial_id=next_trial_id()
    row=dict(subject_id=int(settings.subject_id), run_mode=settings.run_mode, schedule_seed=settings.schedule_seed,
             trial_id=trial_id,block_id=block_id,block_idx=block_idx,condition=condition,**spec,
             **settings.exposure,diagnostic=settings.diagnostic,physical_calibration=False,material_version=settings.material_version)
    def unit(phase,stim=None,keys=(),duration=None):
        u=StimUnit(phase,win,kb,runtime=trigger_runtime)
        if stim:u.add_stim(stim_bank.get(stim))
        set_trial_context(u,trial_id=trial_id,phase=phase,deadline_s=duration,valid_keys=list(keys),block_id=block_id,
                          condition_id=spec['condition_kind'],stim_id=stim,task_factors=spec)
        return u
    for phase,stim,duration in [('fixation','fixation',settings.fixation_duration),('cross',spec['display_id'],settings.cross_duration),('mask','mask',settings.mask_duration)]:
        unit(phase,stim,duration=duration).show(duration=duration,onset_trigger=settings.triggers[phase+'_onset']).to_dict(row)
    if spec['cross_required']:
        primary=unit('cross_report','cross_prompt',settings.cross_keys,settings.report_duration)
        primary.capture_response(keys=settings.cross_keys,duration=settings.report_duration,terminate_on_response=True,
            onset_trigger=settings.triggers['cross_report_onset'],response_trigger={settings.horizontal_key:settings.triggers['horizontal_response'],settings.vertical_key:settings.triggers['vertical_response']},timeout_trigger=settings.triggers['omission']).to_dict(row)
        row.update(primary_score(primary.get_state('response'),spec,settings))
    if spec['target_present']:
        answers=[]
        for phase,keys,responses in [('awareness',settings.awareness_keys,{settings.yes_key:settings.triggers['yes_response'],settings.no_key:settings.triggers['no_response']}),
                ('identification',settings.shape_keys,{key:settings.triggers[f'shape_{i+1}'] for i,key in enumerate(settings.shape_keys)}),
                ('localization',settings.location_keys,{key:settings.triggers[f'location_{i+1}'] for i,key in enumerate(settings.location_keys)})]:
            prompt='awareness_control_prompt' if phase=='awareness' and spec['attention_state']!='inattention' else phase+'_prompt'
            report=unit(phase,prompt,keys,settings.report_duration)
            report.capture_response(keys=keys,duration=settings.report_duration,terminate_on_response=True,
                onset_trigger=settings.triggers[phase+'_onset'],response_trigger=responses,timeout_trigger=settings.triggers['omission']).to_dict(row)
            answers.append(report.get_state('response'))
        row.update(probe_score(*answers,spec,settings))
    unit('intertrial',duration=settings.intertrial_duration).show(duration=settings.intertrial_duration,onset_trigger=settings.triggers['intertrial_onset']).to_dict(row)
    return row
