#!/usr/bin/env python3
from pathlib import Path
import json, re, sys

def run_start(path, identity, mode):
    matches=[r for r in map(json.loads, Path(path).read_bytes().splitlines()) if r.get('kind')=='run_start']
    if len(matches)!=1:
        raise ValueError('expected one run_start')
    row=matches[0]
    sha=row['manifest_sha256']
    if (row['root_id'],row['mode'])!=(identity, mode) or not re.fullmatch('[0-9a-f]{64}',sha):
        raise ValueError('unexpected identity, mode, or digest')
    return sha

def same(a,b):
    return a==b

if __name__=='__main__':
    ref=Path('/tmp3/thsxw_wf/womd_v1/train/womd-s20261006-v1-readcheck/RUN_LINEAGE.jsonl')
    new=Path('/tmp3/thsxw_wf/womd_v1/train/womd-s20261006-v1/RUN_LINEAGE.jsonl')
    a=run_start(ref,'womd-s20261006-v1-readcheck','segment')
    b=run_start(new,'womd-s20261006-v1','train')
    ok=same(a,b)
    print(json.dumps(dict(seed=20261006, readcheck=a, formal=b, equal=ok),sort_keys=True))
    sys.exit(0 if ok else 1)
