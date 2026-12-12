from pathlib import Path
from types import SimpleNamespace
import json,tempfile,hashlib
import pytest
import yaml
from PIL import Image
from src.utils import make_schedule,decode,primary_score,probe_score,reserve_exposure,summarize

ROOT=Path(__file__).resolve().parents[1]
def settings():return SimpleNamespace(**yaml.safe_load((ROOT/'config/config.yaml').read_text(encoding='utf8'))['task'],subject_id=136)

def test_single_irreversible_critical_across_id_range():
    s=settings();quadrants=set()
    for sid in range(101,1000):
        s.subject_id=sid;plan=[decode(x) for x in make_schedule(s)]
        assert len(plan)==9 and [x['ordinal'] for x in plan if x['target_present']]==[3,6,9]
        assert sum(x['condition_kind']=='critical' for x in plan)==1
        assert [x['cross_required'] for x in plan]==[True]*6+[False]*3
        assert (plan[0]['horizontal_px']>plan[0]['vertical_px'])!=(plan[1]['horizontal_px']>plan[1]['vertical_px'])
        quadrants.add(plan[2]['quadrant'])
    assert quadrants=={1,2,3,4}

def test_missing_and_guess_are_not_awareness():
    s=settings();spec=decode(make_schedule(s)[2]);q=s.location_keys[spec['quadrant']-1]
    assert primary_score(None,spec,s)['primary_correct'] is None
    assert probe_score('2','1',q,spec,s)['operational_noticing'] is False
    assert probe_score('1','1',q,spec,s)['operational_noticing'] is True
    assert probe_score(None,'1',q,spec,s)['operational_noticing'] is None
    assert probe_score('1',None,q,spec,s)['operational_noticing'] is None

def test_exposure_persists_and_diagnostics_do_not_pollute():
    with tempfile.TemporaryDirectory() as tmp:
        assert not reserve_exposure(tmp,136,'no',True)['naive_eligible']
        assert not (Path(tmp)/'outputs').exists()
        assert reserve_exposure(tmp,136,'no',False)['naive_eligible']
        assert not reserve_exposure(tmp,136,'no',False)['naive_eligible']
        assert not reserve_exposure(tmp,137,'unknown',False)['naive_eligible']

def test_material_geometry_and_unspoiled_intro():
    manifest=json.loads((ROOT/'references/material_manifest.json').read_text())
    assert len(manifest)==32
    for name,entry in manifest.items():
        p=ROOT/'assets/displays'/name
        assert hashlib.sha256(p.read_bytes()).hexdigest()==entry['sha256']
        im=Image.open(p);assert im.size==(512,512)
        if name.startswith('cross_'):
            width, height, q = map(int, p.stem.split('_')[1:])
            assert sum(im.getpixel((x, 256)) == (0, 0, 0) for x in range(512)) == width
            assert sum(im.getpixel((256, y)) == (0, 0, 0) for y in range(512)) == height
            gray = sum(px == (128, 128, 128) for px in im.getdata())
            assert gray == (400 if q else 0)
            if q:
                cx, cy = (192 if q in (1, 3) else 320), (192 if q in (1, 2) else 320)
                square = im.crop((cx-10, cy-10, cx+10, cy+10))
                assert square.getcolors() == [(400, (128, 128, 128))]
    cfg=yaml.safe_load((ROOT/'config/config.yaml').read_text(encoding='utf8'))
    neutral=cfg['stimuli']['instruction']['text']+cfg['task']['task_name']+str(cfg['subinfo_mapping'])
    assert not any(x in neutral for x in ['方块','正方形','额外','盲视','其他东西'])


def test_session_requires_all_nine_ordered_trials_including_controls():
    rows = [dict(**decode(label), diagnostic=True, naive_eligible=False) for label in make_schedule(settings())]
    summary = summarize(rows)
    assert summary['unexpected_trial_count'] == 1
    assert summary['critical_awareness'] is None
    for malformed in (rows[1:], rows + [rows[-1]], [rows[1], *rows[1:]],
                      [*rows[:5], dict(rows[5], target_present=False), *rows[6:]],
                      [*rows[:7], rows[8], rows[7]]):
        with pytest.raises(ValueError, match='nine-trial'):
            summarize(malformed)


def test_schedule_rejects_subject_aliases_and_shortening():
    s = settings()
    for sid in ('0136', '136.0', 136.5, 100, 1000):
        s.subject_id = sid
        with pytest.raises(ValueError):
            make_schedule(s)
    s.subject_id, s.total_trials = 136, 6
    with pytest.raises(ValueError, match='Three ordered blocks'):
        make_schedule(s)


def test_profiles_preserve_materials_and_protocol():
    def config(name):
        return yaml.safe_load((ROOT / 'config' / name).read_text(encoding='utf8'))
    research = config('config.yaml')
    for name in ('config_qa.yaml', 'config_scripted_sim.yaml', 'config_sampler_sim.yaml'):
        profile = config(name)
        assert all(profile[key] == research[key] for key in ('timing', 'stimuli', 'triggers'))
        assert profile['task']['diagnostic'] is True
        assert make_schedule(SimpleNamespace(**profile['task'], subject_id=136)) == make_schedule(settings())
