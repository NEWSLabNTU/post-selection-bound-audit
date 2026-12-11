"""Post-run checks over separately saved evidence. Run on 241 for full and pair checks."""
import argparse
import json
from pathlib import Path
from copy import deepcopy
from hashlib import sha256
from statistics import median


def check(ok, property_name):
    if not ok:
        raise ValueError(property_name)


def read(path):
    return json.loads(path.read_bytes())


def schema(obj):
    if isinstance(obj,dict):
        forbidden={'center_gt_trajs','center_gt_trajs_mask','trajectory','trajectories','history_xy','coordinates'}
        return not (set(obj)&forbidden) and all(schema(v) for v in obj.values())
    if isinstance(obj,list):
        return all(schema(v) for v in obj)
    return True


def check_pair(root):
    from access_io import Reader
    from rehearse import ROOT
    from registered_scores import Labels
    import numpy as np
    agreement=read(root/'PAIR_ACCEPTANCE.json')
    check(agreement['status']=='pass','paired launcher/oracle')
    readback=read(root/'normal.primary/READ_COUNTS.json')
    def count_ok(r):
        return r['count']==len(r['windows'])==len(set(r['windows']))
    check(count_ok(readback),'P7 actual')
    altered=deepcopy(readback)
    altered['windows'][0]=altered['windows'][1]
    check(not count_ok(altered),'P7 single-field negative')
    class Counted:
        calls=0
        def get(self,wid):
            self.calls+=1
            return np.zeros((60,4)),np.ones(60)
    source=Counted()
    labels=Labels(source,[])
    labels.read('one')
    try:
        labels.read('one')
    except ValueError as exc:
        check(str(exc)=='label window requested more than once' and source.calls==1,'P7 duplicate guard')
    else:
        raise ValueError('P7 duplicate was allowed')
    receipt=read(root/'normal.primary/CERTIFICATE_F3.json')
    check(schema(receipt) and not schema(dict(receipt,center_gt_trajs=[])),'P10 field negative')
    normal=read(root/'normal.primary/ACCESS.json')
    bad=read(root/'digest_mismatch.primary/ACCESS.json')
    check(normal['usable'] and not bad['usable'] and bad['h5_sha256']!=bad['expected_sha256'],'P4 digest')
    print('P7 P10 P4 stored positives and counterexamples PASS')


def check_full(root):
    from rehearse import F3_INPUTS
    import cl149_gate as gate
    b=read(F3_INPUTS)
    rows=gate.read_window_list(*b['files']['windows'])
    matched=gate.read_matched(*b['files']['matched'])
    ids=[list(gate.identity(row)) for row in rows if row['recording_id'] in matched]
    hash_ids=lambda value:sha256(gate.canonical_json(value).encode()).hexdigest()
    a1=read(root/'A1.primary/A1.json')
    f3=read(root/'F3.primary/F3.json')
    check(hash_ids(ids)==f3['identities_sha256']==a1['identities_sha256'],'P2 full')
    changed=deepcopy(ids)
    changed[0][1]+=1
    check(hash_ids(changed)!=f3['identities_sha256'],'P2 one window negative')
    b9=read(root/'PROPERTY_9B.json')
    check(b9['expected']==b9['observed'] and b9['expected']!=b9['changed'],'P9b receipts')
    print('P2 P9b full matched PASS')


def check_guard(root):
    start=read(root/'baseline.json')
    end=read(root/'end.json')
    rows=[read(p) for p in sorted(root.glob('guard_*.json'))]+[end]
    expected=start['baseline']*1.1
    def allowed(s):
        return (s['started']==start['started'] and s['baseline']==start['baseline'] and
                s['threshold']==expected and s['peak']<expected and len(s['window'])==60)
    check(len(rows)>1 and all(allowed(s) for s in rows),'P12 entire guarded copy')
    check(all(a['count']<=b['count'] and a['offset']<=b['offset'] for a,b in zip(rows,rows[1:])),
          'P12 contiguous cumulative monitor')
    changed=dict(end,peak=expected)
    check(not allowed(changed),'P12 one-field stop at equality')
    print('P12 baseline,stopline,highest,observations',start['baseline'],expected,end['peak'],end['count'])


if __name__=='__main__':
    cli=argparse.ArgumentParser()
    cli.add_argument('batch',choices=['pair','full','guard'])
    cli.add_argument('root',type=Path)
    a=cli.parse_args()
    {'pair':check_pair,'full':check_full,'guard':check_guard}[a.batch](a.root)
