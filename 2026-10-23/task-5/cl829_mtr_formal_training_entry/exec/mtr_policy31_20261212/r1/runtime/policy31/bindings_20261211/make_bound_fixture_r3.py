"""Five nonempty folds of generated inputs for ONE bound 241 CPU interface rehearsal."""
import argparse
import csv
from dataclasses import replace
import hashlib
import json
from pathlib import Path
import shutil

import numpy as np
from policy31 import features_v1
from policy31.one_window_smoke import synthetic_window
from policy31.bindings_20261211.bound_launch_r3 import (
    require_31_rows, require_numeric_delta, require_six_equal)
from wfledger.history import action_key, save_cache
from wfledger.ledger import batch_slices
from wfledger.scoring import window_best
from wfledger.storage import canonical, file_sha, json_new

SEEDS=(20261006,20261007,20261008)


def write_scores(root, cache_sha, windows, seed):
    ledger,scores=(root/f'{name}_{seed}' for name in ('ledger','scores'))
    ledger.mkdir(); scores.mkdir()
    header=dict(schema='cl829-mtr-index-v1',packing='formal',batch_size=128,queries=64,scientific_ledger=True,
                model=dict(seed=seed,checkpoint_sha256='0'*64),cache_sha256=cache_sha,K=31,slots=32,store='full',synthetic=True)
    json_new(ledger/'HEADER.json',header)
    ledger_rows=[]; all_actions=[]; all_windows=[]
    for x,w in enumerate(windows):
        acts=[action_key(w,a) for a in w.actions]
        input_shas=[hashlib.sha256(f'synthetic:{seed}:{x}:{j}'.encode()).hexdigest() for j in range(len(acts))]
        ledger_rows.append(dict(window_id=w.identity,key=w.key,vehicle_day=w.vehicle_day,
                                slot_ids=w.slot_ids,candidate_ids=w.candidate_ids,actions=acts,
                                input_sha256=input_shas,batches=batch_slices(len(acts),'formal'),
                                file='w/'+w.identity[:24]+'.npz',shard_sha256='0'*64))
        base=500.0+seed%10+x
        gains=[]
        for j,a in enumerate(acts):
            gain=0.0
            if a['kind'] in ('D','R'):
                gain=float((7*a['slot']+5*a['candidate']+3*x+seed)%31-12)
            gains.append(gain)
            all_actions.append(dict(window_id=w.identity,action=a,input_sha256=input_shas[j],
                                    losses=dict(top1_ade_mm=base-gain,minade_mm=(base-gain)/2,
                                                weighted_ade_mm=(base-gain)*.75,top1=int(j%4==1)),
                                    gains={'top1_ade_mm':gain}))
        all_windows.append(dict(window_id=w.identity,scorable=True,vehicle_day=w.vehicle_day,
                                recording_id=w.key['recording_id'],best=window_best(acts,gains)))
    json_new(ledger/'INDEX.json',dict(header_sha256=file_sha(ledger/'HEADER.json'),windows=ledger_rows))
    lsha=file_sha(ledger/'INDEX.json')
    for name,rows in (('ACTIONS.jsonl',all_actions),('WINDOWS.jsonl',all_windows)):
        (scores/name).write_bytes(b''.join(canonical(r)+b'\n' for r in rows))
    json_new(scores/'RECEIPT.json',dict(status='passed',split='dev',ledger_sha256=lsha,
                                      actions_sha256=file_sha(scores/'ACTIONS.jsonl'),
                                      windows_sha256=file_sha(scores/'WINDOWS.jsonl')))
    return dict(seed=seed,ledger=str(ledger),ledger_sha256=lsha,scores=str(scores),
                receipt_sha256=file_sha(scores/'RECEIPT.json'))


CITIES=('boston','las_vegas','pittsburgh','singapore','\u672a\u8a8d\u8b49')
LS=(0,1,2,3,7)
# Same city-day (fold fixed) has 3 windows. Rotate L to place L=0 and L>0 in every fold.
def fixture_shape(rows):
    from collections import Counter
    hist=Counter(int(r['L_w']) for r in rows)
    days={}
    for r in rows:
        days.setdefault(r['vehicle_day'],set()).add((r['city_stratum'],int(r['fold'])))
    if (not {0,1}.issubset(hist) or len(hist)<5 or
        {r['city_stratum'] for r in rows}!=set(CITIES) or
        {int(r['fold']) for r in rows}!=set(range(5)) or
        not any(n>1 for n in Counter(r['vehicle_day'] for r in rows).values()) or
        any(len(x)!=1 for x in days.values())):
        raise ValueError('rehearsal shape does not cover required L, repeated day, cities and folds')
    return dict(sorted(hist.items()))

def make(root, bound):
    scratch=root/'fixture'; scratch.mkdir()
    windows=[]; foldrows=[]
    def pad_candidates(w,l):
        return {k: np.repeat(v[:1],l,axis=0) for k,v in w.candidates.items()}
    for fold,city in enumerate(CITIES):
        for j in range(4):
            i=4*fold+j
            l=(0,1, LS[2+fold%3], LS[2+(fold+1)%3])[j]
            w=synthetic_window()
            day=f'FABRICATED_day_{fold}'
            slots=w.slot_ids if l else w.slot_ids[:9]+(None,)*23
            s0={k:v.copy() for k,v in w.s0.items()}
            if not l:
                for v in s0.values():
                    v[9:]=0
            windows.append(replace(w,key=dict(w.key,recording_id=f'FABRICATED_rec_{fold}',anchor_us=i),
                                   vehicle_day=day, slot_ids=slots, s0=s0,
                                   candidate_ids=tuple(f'cand{k:02}' for k in range(l)),
                                   candidates=pad_candidates(w,l)))
        foldrows.append((day,city,fold))
    cache=scratch/'native_history'
    identities={k:hashlib.sha256(k.encode()).hexdigest() for k in
                ('h5_sha256','window_manifest_sha256','projection_sha256','source_sha256')}
    cache_sha=save_cache(cache,windows,identities)
    folds=scratch/'folds.csv'
    folds.write_text('vehicle_day,city_stratum,fold\n'+''.join(f'{d},{c},{i}\n' for d,c,i in foldrows),
                     encoding='utf-8')
    f=scratch/'features'
    if features_v1.main(['--cache',str(cache),'--cache-index-sha256',cache_sha,'--folds-csv',str(folds),
                         '--folds-sha256',file_sha(folds),'--out',str(f)]):
        raise RuntimeError('fabricated features failed')
    with (f/'eval_windows.csv').open(encoding='utf-8',newline='') as a:
        rows=list(csv.DictReader(a))
    print('WF31_G1_SHAPE', json.dumps(fixture_shape(rows)), 'folds=5 cities=5 days=5 windows_per_day=4',flush=True)
    refused('G1_only_L2',lambda:fixture_shape([dict(r,L_w='2') for r in rows]),
            'rehearsal shape')
    p=json.loads(bound.read_text(encoding='utf-8'))
    ls=[len(w.candidate_ids) for w in windows]
    p.update(kind='real',device='cpu',gpu_uuid='',threads=1,budgets='1',batch=8,rank_windows=2,rank_pairs=4,
             replicates=16,cache=str(cache),cache_sha256=cache_sha,folds=str(folds),folds_sha256=file_sha(folds),
             features=str(f),features_sha256=file_sha(f/'MANIFEST.json'),columns_sha256=file_sha(f/'columns_v1_0.csv'),
             matched=str(root/'runtime/inputs/development_v2_matched_recordings.csv'),
             stat_inference=str(root/'runtime/inputs/stat_inference.py'),
             expected_counts=dict(evaluation_windows=len(ls),replaceable_windows=sum(l>0 for l in ls),
                                  replacement_rows=31*sum(ls),deletion_rows=31*sum(l>0 for l in ls)),
             output_root=str(root/'fake_real_outputs'),
             seeds=[write_scores(scratch,cache_sha,windows,s) for s in SEEDS])
    lock=scratch/'FAKE_DELTA_LOCK.json'; d=3.1415926535897931
    json_new(lock,dict(delta_mtr_mm=d,delta_mtr_mm_repr=repr(d),seeds={str(e['seed']):dict(formal_sha256=e['ledger_sha256']) for e in p['seeds']}))
    p.update(delta_mm=d,delta_lock=str(lock),delta_lock_sha256=file_sha(lock))
    # Every input originates inside this generated rehearsal root. The DEV marker routes
    # fabrications through the production interfaces without referencing production data.
    for key in ('cache','folds','features','matched','stat_inference','output_root'):
        Path(p[key]).resolve().relative_to(root)
    for entry in p['seeds']:
        for key in ('ledger','scores'):
            Path(entry[key]).resolve().relative_to(root)
    json_new(root/'FAKE_REAL_PROFILE.json',p)
    print('WF31_FIXTURE_CREATED',len(windows),len(foldrows),flush=True)

def refused(name, fn, needle):
    try:
        fn()
    except (PermissionError,ValueError) as e:
        if needle not in str(e):
            raise
        print('WF31_SINGLE_FIELD_REFUSED',name,str(e),flush=True)
    else:
        raise RuntimeError('single-field alteration not refused: '+name)

def exercise(root):
    import copy
    import subprocess
    import sys
    from policy31.bindings_20261211.bound_launch_r3 import check_authority, convert_stage, require_reservation
    profile=root/'FAKE_REAL_PROFILE.json'
    p=json.loads(profile.read_bytes()); ph=file_sha(profile)
    out=Path(p['output_root'])
    authorities=root/'SYNTHETIC_AUTHORITY_ONLY'; authorities.mkdir()
    log=authorities/'FABRICATED_ACCESS_LOG.txt'
    entries={}
    with log.open('xb') as f:
        for k in (*map(str,SEEDS),'own','additive','loso_mean'):
            line=f'FABRICATED REHEARSAL ONLY reservation {k}\n'.encode()
            entries[k]=dict(official_log=str(log), byte_offset=f.tell(),byte_count=len(line),
                            record_sha256=hashlib.sha256(line).hexdigest())
            f.write(line)
    def authority(name, u):
        path=authorities/(name+'.json')
        json_new(path,u)
        return path,file_sha(path)
    c=dict(approved=True,stage='convert',profile_sha256=ph,access_reservations=entries)
    cp,ch=authority('FAKE_CONVERT',c)
    for name,change in (('approved_false',dict(approved=False)),('wrong_stage',dict(stage='fit'))):
        vp,vh=authority(name,dict(c,**change))
        refused(name,lambda:check_authority(p,'convert',ph,vp,vh),'authority not bound')
    o=copy.deepcopy(c); o['access_reservations'][str(SEEDS[-1])]['byte_offset']+=1
    vp,vh=authority('one_byte_offset',o)
    refused('one_byte_offset_seed08',lambda:convert_stage(p,out,check_authority(p,'convert',ph,vp,vh)),
            'official pre-open reservation differs')
    assert not out.exists()
    bad=copy.deepcopy(p)
    bad['seeds'][-1]['receipt_sha256']='0'*64
    refused('G3_last_receipt',lambda:convert_stage(bad,out,c),'digest mismatch')
    assert not out.exists()
    print('WF31_G3_REFUSALS_BEFORE_OUTPUT_OR_PROJECTION',flush=True)
    def launch(stage,ap,ah):
        cmd=[sys.executable,'-B','-m','policy31.bindings_20261211.bound_launch_r3',
             '--profile',str(profile),'--expect-sha',ph,'--stage',stage,
             '--authority',str(ap),'--authority-sha',ah]
        print('WF31_FAKE_LAUNCH',json.dumps(cmd),flush=True)
        return cmd
    subprocess.run(launch('convert',cp,ch),check=True)
    receipt=json.loads((out/'CONVERSION_RECEIPT.json').read_bytes())
    up,uh=authority('FAKE_TABLE_UNLOCK',dict(format='cl162-real-label-unlock-v1',accept_real_labels=True,**receipt))
    f=dict(c,stage='fit',label_header_sha256=receipt['label_header_sha256'],unlock=str(up),unlock_sha256=uh)
    for name,change,needle in (
        ('wrong_header',dict(label_header_sha256='0'*64),'assembled table differs from fit authority'),
        ('wrong_unlock_sha',dict(unlock_sha256='0'*64),'unlock bytes differ from fit authority')):
        vp,vh=authority(name,dict(f,**change))
        bad_run=subprocess.run(launch('fit',vp,vh),capture_output=True,text=True)
        if bad_run.returncode==0 or needle not in bad_run.stderr or (out/'fits').exists():
            raise RuntimeError(f'{name}: did not stop at the expected pre-fit check: {bad_run.stderr}')
        print('WF31_SINGLE_FIELD_REFUSED',name,needle,flush=True)
    fp,fh=authority('FAKE_FIT',f)
    subprocess.run(launch('fit',fp,fh),check=True)
    profile_copy=dict(p,delta_mm=str(p['delta_mm']))
    refused('A3_delta_string',lambda:require_numeric_delta(profile_copy),'locked native numeric')
    profile_copy=dict(p,delta_mm=2.488)
    refused('A3_delta_rounded',lambda:require_numeric_delta(profile_copy),'locked native numeric')
    shadow=root/'single_field_violations'
    feature_shadow=shadow/'features'
    shutil.copytree(Path(p['features']),feature_shadow)
    index=feature_shadow/'windows_index.csv'
    with index.open(newline='',encoding='utf-8') as h:
        r=csv.DictReader(h); fields=r.fieldnames; rows=list(r)
    rows[0]['n_rows']=str(int(rows[0]['n_rows'])-1)
    with index.open('w',newline='',encoding='utf-8') as h:
        w=csv.DictWriter(h,fieldnames=fields,lineterminator='\n'); w.writeheader(); w.writerows(rows)
    refused('A2_one_count',lambda:require_31_rows(feature_shadow),'31-slot action count')
    base=out/'fits'
    variant=shadow/'shared'
    shutil.copytree(base/'additive_base',variant)
    a=variant/'actions/G_direct_s20261006.csv'
    a.write_bytes(a.read_bytes().replace(b'window_id',b'window_IX',1))
    refused('A1_one_06_byte',lambda:require_six_equal(base/'own_base',variant),'G_direct_s20261006.csv')
    for f in (profile,cp,log,fp,up,out/'CONVERSION_RECEIPT.json',base/'FIT_COMPARISON_RECEIPT.json'):
        print('WF31_RECORD_SHA',file_sha(f),str(f),flush=True)

if __name__=='__main__':
    ap=argparse.ArgumentParser()
    ap.add_argument('root',type=Path)
    ap.add_argument('formal_candidate',type=Path)
    a=ap.parse_args()
    make(a.root.resolve(),a.formal_candidate)
    exercise(a.root.resolve())
