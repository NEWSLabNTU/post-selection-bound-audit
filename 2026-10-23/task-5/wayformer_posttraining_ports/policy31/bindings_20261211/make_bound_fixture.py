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
from policy31.bindings_20261211.bound_launch import (
    require_31_rows, require_numeric_delta, require_six_equal)
from wfledger.history import action_key, save_cache
from wfledger.ledger import batch_slices
from wfledger.scoring import window_best
from wfledger.storage import canonical, file_sha, json_new

SEEDS=(20261006,20261007,20261008)


def write_scores(root, cache_sha, windows, seed):
    ledger,scores=(root/f'{name}_{seed}' for name in ('ledger','scores'))
    ledger.mkdir(); scores.mkdir()
    header=dict(schema='cl787-ledger-v1',packing='formal',batch_size=128,
                cache_sha256=cache_sha,K=31,slots=32,store='full',synthetic=True)
    json_new(ledger/'HEADER.json',header)
    ledger_rows=[]; all_actions=[]; all_windows=[]
    for x,w in enumerate(windows):
        acts=[action_key(w,a) for a in w.actions]
        input_shas=[hashlib.sha256(f'synthetic:{seed}:{x}:{j}'.encode()).hexdigest() for j in range(len(acts))]
        ledger_rows.append(dict(window_id=w.identity,key=w.key,vehicle_day=w.vehicle_day,
                                slot_ids=w.slot_ids,candidate_ids=w.candidate_ids,actions=acts,
                                input_sha256=input_shas,batches=batch_slices(len(acts),'formal')))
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
    json_new(scores/'RECEIPT.json',dict(status='passed',split='synthetic',ledger_sha256=lsha,
                                      actions_sha256=file_sha(scores/'ACTIONS.jsonl'),
                                      windows_sha256=file_sha(scores/'WINDOWS.jsonl')))
    return dict(seed=seed,ledger=str(ledger),ledger_sha256=lsha,scores=str(scores),
                receipt_sha256=file_sha(scores/'RECEIPT.json'))


def make(root, bound):
    scratch=root/'fixture'
    scratch.mkdir()
    windows=[]
    for i in range(10):
        w=synthetic_window()
        windows.append(replace(w,key=dict(w.key,recording_id=f'generated_recording_{i}',anchor_us=i),
                               vehicle_day=f'generated_day_{i}'))
    cache=scratch/'native_history'
    identities={k:hashlib.sha256(k.encode()).hexdigest() for k in
                ('h5_sha256','window_manifest_sha256','projection_sha256','source_sha256')}
    cache_sha=save_cache(cache,windows,identities)
    folds=scratch/'folds.csv'
    folds.write_text('vehicle_day,city_stratum,fold\n'+''.join(f'{w.vehicle_day},generated,{i%5}\n' for i,w in enumerate(windows)),
                     encoding='utf-8')
    f=scratch/'features'
    rc=features_v1.main(['--cache',str(cache),'--cache-index-sha256',cache_sha,'--folds-csv',str(folds),
                         '--folds-sha256',file_sha(folds),'--out',str(f)])
    if rc:
        raise RuntimeError('synthetic features failed')
    p=json.loads(bound.read_text(encoding='utf-8'))
    p.update(kind='synthetic',device='cpu',gpu_uuid=None,threads=1,budgets='1',batch=8,rank_windows=2,rank_pairs=4,
             replicates=16,cache=str(cache),cache_sha256=cache_sha,folds=str(folds),folds_sha256=file_sha(folds),
             features=str(f),features_sha256=file_sha(f/'MANIFEST.json'),columns_sha256=file_sha(f/'columns_v1_0.csv'),
             matched=str(root/'runtime/inputs/development_v2_matched_recordings.csv'),
             stat_inference=str(root/'runtime/inputs/stat_inference.py'),
             expected_counts=dict(evaluation_windows=10,replaceable_windows=10,
                                  replacement_rows=10*31*2,deletion_rows=10*31),
             output_root=str(root/'synthetic_outputs'),
             seeds=[write_scores(scratch,cache_sha,windows,s) for s in SEEDS])
    json_new(root/'SYNTHETIC_PROFILE.json',p)
    print('WF31_FIXTURE_CREATED',len(windows),len({i%5 for i in range(len(windows))}),flush=True)


def negative(root):
    f=root/'fixture/features'
    out=root/'synthetic_outputs/fits'
    shadow=root/'single_field_violations'
    shutil.copytree(f,shadow/'rows')
    p=shadow/'rows/windows_index.csv'
    with p.open(newline='',encoding='utf-8') as g:
        reader=csv.DictReader(g); fields=reader.fieldnames; rows=list(reader)
    rows[0]['n_rows']=str(int(rows[0]['n_rows'])-1)
    with p.open('w',newline='',encoding='utf-8') as g:
        w=csv.DictWriter(g,fieldnames=fields,lineterminator='\n'); w.writeheader(); w.writerows(rows)
    variant=shadow/'shared'
    shutil.copytree(out/'additive_base',variant)
    a=variant/'actions/G_direct_s20261006.csv'
    payload=a.read_bytes()
    a.write_bytes(payload.replace(b'window_id',b'window_IX',1))
    profile=json.loads((root/'SYNTHETIC_PROFILE.json').read_text(encoding='utf-8'))
    profile['delta_mm']=str(profile['delta_mm'])
    for name,fn,args,needle in (
        ('rows',require_31_rows,(shadow/'rows',),'31-slot action count'),
        ('six',require_six_equal,(out/'own_base',variant),'G_direct_s20261006.csv'),
        ('delta',require_numeric_delta,(profile,),'locked native numeric')):
        try:
            fn(*args)
        except ValueError as e:
            if needle not in str(e):
                raise
            print('WF31_SINGLE_FIELD_REFUSED',name,str(e),flush=True)
        else:
            raise RuntimeError('single-field alteration not refused: '+name)


if __name__=='__main__':
    ap=argparse.ArgumentParser()
    ap.add_argument('op',choices=('generate','negative'))
    ap.add_argument('root',type=Path)
    ap.add_argument('--formal-candidate',type=Path)
    a=ap.parse_args()
    if a.op=='generate':
        make(a.root,a.formal_candidate)
    else:
        negative(a.root)
