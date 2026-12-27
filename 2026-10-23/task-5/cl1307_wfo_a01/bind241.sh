set -eu
date -Is
command -v nvidia-smi
command -v tmux
hostname
stat -c '%n %U %G %a' /home/thsxw
test -w /home/thsxw
/usr/bin/python3 -B -I -S - <<'PY'
from pathlib import Path
import json,hashlib,os
base=Path('/mnt/evo/thsxw/womd_eval')
H=lambda b:hashlib.sha256(b).hexdigest()
P=base/'wf_p7_cl1020'
for i,seal_h in zip((6,7,8),['9a3472df78834946fb9a1c7ab345b03830771542f733f267a3fbb7477b2a6493','edb72c88fb1bcfa6b6d9291e4941350395f09197bcbec54a67ca5ce6a10775dc','c5f37173355f765f5c9582f3a12b1a175c323f69710ada374380a3160fda5614']):
    f=(P if i<8 else Path('/home/thsxw/wf_p7_cl1020'))/('sets/s0%d_full_actions'%i)
    p6=base/'wf_p6_cl1020'/('s0%d'%i)
    b=(f/'SEAL.json').read_bytes()
    assert H(b)==seal_h
    def verified(n):
        v=(f/n).read_bytes()
        assert H(v)==json.loads(b)['files'][n]['sha256']
        return json.loads(v)
    s=verified('START.json');h=verified('HEADER.json');p=s['params']
    print('seed',i,'argv',H(json.dumps(p,sort_keys=True).encode())==s['params_sha256'],p['output']==str(f),h['actions_by_kind'],h['windows'],h['actions'])
    print('code',[(n,v) for n,v in h['code'].items() if n.startswith('wfledger/') or n=='ref_xy30.py'])
    raw=(p6/'MANIFEST.json').read_bytes()
    assert H(raw)==p['landing_manifest_sha256'] and str(p6)==p['landing']
    sources=0
    for r in json.loads(raw)['files']:
        n=r['name']
        if n.startswith('source/') or n in (p['checkpoint'],p['config']):
            v=p6/'files'/n
            assert v.resolve(strict=True)==v and os.access(v,os.R_OK)
            if n==p['checkpoint']:assert v.stat().st_size==r['bytes']
            else:assert H(v.read_bytes())==r['sha256']
            sources+=1
    print('bound files incl checkpoint stat',sources,'ledger index bytes', (f/'ledger/INDEX.json').stat().st_size)
PY
