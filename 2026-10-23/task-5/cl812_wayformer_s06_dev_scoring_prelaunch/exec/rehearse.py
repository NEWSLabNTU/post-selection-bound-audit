"""Prepare a private fixture and exercise the normal CLI, with pinned requests and stored console receipts."""
import argparse
from collections import Counter
from copy import deepcopy
import hashlib
import json
import os
from pathlib import Path
import subprocess
import sys

import h5py
import numpy as np
from wfledger.storage import canonical, digest, file_sha, json_new
from access_io import ROOT, REAL_H5
from f3_inputs import require
from preconditions import ledger_from, window_set_sha256

BUNDLE = Path(__file__).resolve().parent
F3_INPUTS = BUNDLE/'S03_INPUTS.json'
FILES = BUNDLE/'paired'
FORMAL_SHA = '0010142df508811959bb2d0f31118ce3bbcdfcd62e6c643bd2a23e0ef51aff95'


def ref(p):
    return dict(path=str(p), sha256=file_sha(p))


def new(p, value):
    json_new(p,value)
    return ref(p)


def invoke(root, name, mode, req, success=True):
    request = new(root/(name+'.request.json'),req)
    argv = [sys.executable,'-B',str(BUNDLE/'scoring_entries.py'),mode,request['path'],request['sha256']]
    result = subprocess.run(argv, stdout=subprocess.PIPE, stderr=subprocess.PIPE)
    receipt = dict(request=request, mode=mode, rc=result.returncode, expected_success=success,
                   stdout=result.stdout.decode(), stderr=result.stderr.decode())
    json_new(root/(name+'.launch.json'), receipt)
    print('LAUNCH',name,mode,'expected success',success,'observed rc',result.returncode,flush=True)
    if success != (result.returncode == 0):
        raise ValueError(f'launcher result differs: {name}: '+receipt['stderr'][-1000:])


def read(p):
    return json.loads(Path(p).read_bytes())


def stamp_input(req, root, name):
    req['destination'] = str(root/(name+'.primary'))
    req['backup'] = str(root/(name+'.backup'))
    return req


def prepare(scope, root):
    paired = scope == 'pair'
    pack = read(FILES/'packing_receipt.json')
    formal = dict(path=str(ROOT/'ledgers'/('pair_formal' if paired else 'formal')),
                  sha256=pack['formal_sha256'] if paired else FORMAL_SHA)
    ledger = ledger_from(formal,'formal')
    root.mkdir()
    # Recreate the shared log format and its checked ordinal without importing historical access contents.
    (root/'ACCESS_LOG.md').write_text((BUNDLE/'log-format.md').read_text(encoding='utf-8'), encoding='utf-8')
    prov = read(BUNDLE/'dev_bindings.json')
    bindings = read(F3_INPUTS)
    from f3_inputs import load_sources
    _,_,windows,matched,manifest = load_sources(bindings)
    require(file_sha(prov['provenance']['path']) == prov['provenance']['sha256'], 'group mapping provenance differs')
    lookup_group = {}
    with open(prov['provenance']['path'], encoding='utf-8') as f:
        for line in f:
            row = json.loads(line)
            key = str(row['scenario_id']),str(row['center_objects_id'])
            require(key not in lookup_group, 'ambiguous provenance group')
            lookup_group[key] = row['group_name']
    groups = {}
    with h5py.File(root/'synthetic.h5','x') as h:
        for meta in ledger.windows:
            key = meta['key']
            pair = key['recording_id'], key['anchor_us']
            entry = manifest[pair]
            group_name = lookup_group[str(entry['scenario_id']),key['center_id']]
            groups[meta['window_id']] = group_name
            g = h.create_group(group_name)
            # All positions are copied from a model forecast (or zero for unused unmatched windows).
            coords = np.zeros((60,4),dtype=np.float32)
            if paired or key['recording_id'] in matched:
                t,p,top = ledger.read_predictions(meta)
                coords[:,:2] = t[0,top[0],:,:2]
            g.create_dataset('center_gt_trajs',data=coords)
            g.create_dataset('center_gt_trajs_mask',data=np.ones(60,dtype=bool))
    registration = new(root/'synthetic_registration.json',dict(scope=scope,purpose='synthetic CL812 rehearsal'))
    unlocks = {purpose:new(root/(purpose+'.unlock.json'),dict(registration_sha256=registration['sha256'],
                       registration_path=registration['path'],purpose=purpose,
                       phrase=f"DEV-UNBLIND:{purpose}:{registration['sha256']}",constructed=True))
               for purpose in ('minimum_usability_gate','scoring')}
    ws = window_set_sha256(ledger)
    binding = dict(seed=20261006,checkpoint_sha256=ledger.header['model']['checkpoint_sha256'],
                   formal_sha256=formal['sha256'],cache_sha256=ledger.header['cache_sha256'],
                   input_window_set_sha256=ws,code_sha256=file_sha(BUNDLE/'run_cl807.py'))
    counts = Counter(a['kind'] for m in ledger.windows for a in m['actions'])
    mock = '构造，只供演练'
    receipts = {}
    for gate, evidence in [('RANK', dict(counts)),('B10',dict(informative=1,order_sha256=digest(b'synthetic order'),
                                                             raw_sha256=digest(b'synthetic raw')))]:
        receipts[gate] = new(root/('production_'+gate+'.json'),dict(gate=gate,status='pass',binding=binding,
                             window_set_sha256=ws,scope='production',evidence=evidence,constructed=mock))
    config = dict(split='synthetic',run_root=str(root),formal=formal,unlocks=unlocks,receipts=receipts,
                  h5_path=str(root/'synthetic.h5'),h5_sha256=file_sha(root/'synthetic.h5'), log=str(root/'ACCESS_LOG.md'),
                  groups=new(root/'groups.json',groups), f3_inputs=ref(F3_INPUTS),
                  cache=str(BUNDLE/'pair_cache') if paired else '/home/thsxw/cl788/full01_20261130_s05/full/cache',
                  rehearsal_list=paired)
    if paired:
        config.update(certificate=dict(path=str(ROOT/'ledgers/pair_certificate'),sha256=pack['certificate_sha256']),
                      packing=ref(FILES/'packing_receipt.json'))
        config['receipts']['disposition'] = ref(FILES/'access_check.json')
    new(root/'base.json', config)
    return config


def run_a1_f3(root, config):
    req = stamp_input(deepcopy(config),root,'A1')
    invoke(root,'A1','a1',req)
    a1 = Path(req['destination'])/'A1.json'
    config.update(a1=ref(a1), identities_sha256=read(a1)['identities_sha256'])
    req = stamp_input(deepcopy(config),root,'F3')
    invoke(root,'F3','f3',req)
    f3 = Path(req['destination'])/'F3.json'
    config['receipts']['F3'] = ref(f3)
    return read(f3)


def compare_full(root, config, f3):
    from f3_inputs import assemble, describe_certificate
    ledger = ledger_from(config['formal'],'formal')
    scorer,_,asm,wids = assemble(ledger,config['cache'],read(F3_INPUTS))
    gm = read(config['groups']['path'])
    raw = {}
    with h5py.File(root/'synthetic.h5','r') as f:
        for wid in wids.values():
            group = f[gm[wid]]
            raw[wid] = group['center_gt_trajs'][()],group['center_gt_trajs_mask'][()]
    observed = describe_certificate(scorer,asm,wids,raw)
    expected = dict(identities_sha256=f3['identities_sha256'],comparisons={
        k:{f:v[f] for f in ('computable','mean_mm','upper_mm')} for k,v in f3['comparisons'].items()})
    require(all(v['computable'] for v in expected['comparisons'].values()), 'full F3 lacks eligible comparisons')
    require(canonical(observed) == canonical(expected), 'full numeric or membership identity differs')
    wid = next(iter(wids.values()))
    raw[wid][0][0,0] += np.float32(100)
    changed = describe_certificate(scorer,asm,wids,raw)
    require(canonical(changed) != canonical(expected), 'scored coordinate negative control unchanged')
    new(root/'PROPERTY_9B.json',dict(expected=expected,observed=observed,changed=changed,changed_window=wid,
                                    equal_bytes=True))


if __name__ == '__main__':
    ap = argparse.ArgumentParser()
    ap.add_argument('scope', choices=('pair','full'))
    ap.add_argument('rootname')
    args = ap.parse_args()
    root = ROOT/args.rootname
    require(root.parent == ROOT, 'invalid root name')
    cfg = prepare(args.scope,root)
    f3 = run_a1_f3(root,cfg)
    if args.scope == 'full':
        compare_full(root,cfg,f3)
    else:
        from verify_pair import exercise
        exercise(root,cfg,f3)
