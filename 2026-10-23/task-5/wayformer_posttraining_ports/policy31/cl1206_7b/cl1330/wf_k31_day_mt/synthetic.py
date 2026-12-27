"""Only the immutable PC22 mock indexes. All policy choices and losses below are fictitious."""
from pathlib import Path
import json, sys, math
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent))
from wf_k31_day_mt import adapter as a

PINS = ('0e14c1adc9b313dac1b563465e5158f9eaba348cfe62fdf2c6b5eb0a079be27f',
        'd36a189c87a7ceaa3cc84ed981c057e723ae872b62185bef0a0f97081b2fb9c4',
        'c6d54d2cea56a760c624dd94ac6b975fc0ad5167d0cec1d60657270aef497c5c')
def fixtures():
    stages = []
    for seed, pin in zip(a.day.SYSTEMS, PINS):
        raw = (HERE.parent/'split/pc22/check01/home'/('s%d'%seed)/'INDEX.json').read_bytes()
        assert a.digest(raw)==pin
        windows = json.loads(raw)['windows']
        assert len(windows)==101 and sum(len(w['actions']) for w in windows)==10952
        meta, menus, acted, picks, bands = [], [], [], [], []
        ref = dict(acted=[],slot=[],candidate_index=[],feature_row=[])
        offset = 0
        for i,w in enumerate(windows):
            k = w['key']
            assert k['recording_id'].startswith('SYNTH_ONLY_')
            L = len(w['candidate_ids'])
            meta.append(dict(key=json.dumps([k['recording_id'],k['anchor_us'],k['center_id']]),
                             day=w['vehicle_day'],recording=k['recording_id'],excess=L,
                             vehicle='v%d'%(i%7),date='t%d'%(i//7),city=a.day.CITIES[i%5]))
            swaps = [j for j,r in enumerate(w['actions']) if r['kind']=='R']
            hit = L>0 and i%3!=1
            acted.append(hit)
            picks.append(swaps[-1] if swaps else -1)
            menus.append(swaps if hit else [])
            bands.append(0 if L else -1)
            ref['acted'].append(bool(L))
            ref['slot'].append(1)
            ref['candidate_index'].append(0)
            ref['feature_row'].append(offset)
            offset += len(swaps)
        def pick(ids):
            return dict(selected=ids,shortfall=0,requested=len(ids),available=len(ids))
        chosen = [i for i,v in enumerate(acted) if v]
        match = dict(system=pick(chosen),recording_match_available=True,
                     recordings={m['recording']:pick([i] if acted[i] else []) for i,m in enumerate(meta)})
        private = dict(S=dict(acted=acted,ungated_row=picks),A_S=dict(acted=acted,menus=menus),
                       cells=dict(L_band=bands),W_S=match,W_N6=match)
        stages.append((seed,pin,windows,private,dict(P_del=ref,G_direct=ref)))
    return dict(schema='wf-apply-metadata-proposal-2',rows=meta), stages

def fake_losses(meta, stages):
    losses = {}
    for m,(seed,_,windows,private,_) in enumerate(stages):
        entries = losses[seed] = {}
        for i,(r,w) in enumerate(zip(meta['rows'],windows)):
            v = (i%13+1)*0.125 + m
            entry = entries[r['key']] = {'S0':80.,'C-med':70.,'N6':70.-v if r['excess'] else 70.,
                                         'M1':70.-2*v,'M2':70.+v,'n6u':70.-v}
            for j,x in enumerate(w['actions']):
                if x['kind']=='D': entry['a:%d'%j] = 60.+x['slot']
                if x['kind']=='R':
                    entry['a:%d'%j] = 50.+x['candidate']
                    entry['b:%d'%j] = 54.+v+j/1024
    return losses

def run():
    meta, stages = fixtures()
    blob = a.prepare(meta,stages,4.125)
    pin = a.digest(blob)
    losses = fake_losses(meta,stages)
    got = a.analyze(blob,pin,losses)
    t = got['tables']
    assert len(t)==16 and all(tuple(v)==('20261006','20261007','20261008','average') for v in t.values())
    assert len(got['bundles'])==1
    for name, expected in [('theta1',1900/101),('theta2',1500/101),('theta3',75/101),('theta4',1100/101)]:
        assert math.isclose(t[name]['average']['point'],expected,abs_tol=1e-12)
    assert t['N6-C-med']['average']['day']['usable']
    assert got['theta_references']['theta2']==[0.,4.125]
    assert all(t[name]['average']['point'] is not None for name in t)
    print(json.dumps(dict(synthetic_only=True,seeds=3,windows_each=101,actions_each=10952,
        seal=pin,result_sha=a.digest(a.enc(got)),effects=16,cells=64,
        seed=a.day.SEED,replicates=a.day.REPLICATES,bundles=1,
        index=got['bundles'][0]['sha256'],theta_signs=True,common_day=True)))
if __name__=='__main__':run()
