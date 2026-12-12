"""Exact expectation-state plan and task-specific response/exposure policy."""
import random
from pathlib import Path

def make_schedule(settings):
    if (settings.total_blocks, settings.trial_per_block, settings.total_trials) != (3, 3, 9):
        raise ValueError('Three ordered blocks of three trials are required')
    sid = int(settings.subject_id)
    if not 101 <= sid <= 999 or str(sid) != str(settings.subject_id):
        raise ValueError('subject_id must be a three-digit integer from 101 to 999')
    rng=random.Random(int(settings.overall_seed)+sid);labels=[]
    first=rng.randrange(2)
    for block,kind in enumerate(['inattention','divided','full']):
        for i in range(3):
            a,b=rng.choice(settings.length_pairs)
            orient=(first if i==0 else 1-first) if block==0 and i<2 else rng.randrange(2)
            h,v=(a,b) if orient==0 else (b,a)
            present=i==2;q=rng.randrange(1,5) if present else 0
            name=('critical' if present else 'baseline') if block==0 else kind+('_target' if present else '_baseline')
            labels.append(f'{name}|{block*3+i+1}|{h}|{v}|{q}')
    return labels

def decode(label):
    kind,ordinal,h,v,q=label.split('|');h,v,q=int(h),int(v),int(q)
    return dict(condition_kind=kind,ordinal=int(ordinal),horizontal_px=h,vertical_px=v,quadrant=q,
                target_present=q!=0,cross_required=not kind.startswith('full'),
                attention_state='full' if kind.startswith('full') else 'divided' if kind.startswith('divided') else 'inattention',
                display_id=f'cross_{h}_{v}_{q}')

def primary_score(response,spec,settings):
    expected=settings.horizontal_key if spec['horizontal_px']>spec['vertical_px'] else settings.vertical_key
    return {'primary_response':response,'primary_correct':None if response is None else response==expected,'primary_omission':response is None,'primary_expected':expected}

def probe_score(awareness,shape,location,spec,settings):
    aware=None if awareness is None else awareness==settings.yes_key
    identity=None if shape is None else shape==settings.square_key
    loc=None if location is None else location==settings.location_keys[spec['quadrant']-1]
    complete=all(v is not None for v in (aware,identity,loc))
    return dict(awareness_report=aware,identity_correct=identity,location_correct=loc,
        probes_complete=complete,operational_noticing=(aware and (identity or loc)) if complete else None)

def reserve_exposure(root,subject_id,prior_exposure,diagnostic):
    if diagnostic:return {'prior_exposure':prior_exposure,'repeat_subject_id':False,'naive_eligible':False,'exposure_recorded':False}
    path=Path(root)/'outputs/exposure_history'/f'{int(subject_id)}.started'
    path.parent.mkdir(parents=True,exist_ok=True)
    try:
        with path.open('x',encoding='utf8') as f:f.write('Started; a repeat is not eligible as a naive observation.\n')
        repeated=False
    except FileExistsError:repeated=True
    return dict(prior_exposure=prior_exposure,repeat_subject_id=repeated,naive_eligible=prior_exposure=='no' and not repeated,exposure_recorded=True)

def summarize(rows):
    expected = ('baseline', 'baseline', 'critical', 'divided_baseline', 'divided_baseline',
                'divided_target', 'full_baseline', 'full_baseline', 'full_target')
    if len(rows) != len(expected) or any(
        row.get('ordinal') != i or row.get('condition_kind') != kind
        or row.get('target_present') is not (i in (3, 6, 9))
        or row.get('cross_required') is not (i <= 6)
        for i, (row, kind) in enumerate(zip(rows, expected), 1)
    ):
        raise ValueError('Complete ordered nine-trial protocol required for session summary')
    primary, critical, full = rows[:6], rows[2], rows[8]
    return dict(n_trials=len(rows),unexpected_trial_count=1,diagnostic=critical['diagnostic'],naive_eligible=critical['naive_eligible'],
        primary_correct=sum(r.get('primary_correct') is True for r in primary),primary_trials=len(primary),
        critical_awareness=critical.get('awareness_report'),critical_identity=critical.get('identity_correct'),critical_location=critical.get('location_correct'),
        full_attention_awareness=full.get('awareness_report'),full_attention_identity=full.get('identity_correct'),full_attention_location=full.get('location_correct'),
        interpretation='Single synthetic/participant observation; not an awareness rate, norm, clinical score or retest estimate.')
