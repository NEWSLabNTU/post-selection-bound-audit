set -eu
/usr/bin/python3 -B - <<'DEC05'
"""Read back private rehearsal artifacts on 241; print summaries, not score rows."""
import hashlib
import json
from pathlib import Path

root = Path('/home/thsxw/cl812_s06_rehearsal_01/dec05_pair_01/run')
dest = root/'score.primary'
def read(p):
    return json.loads(p.read_bytes())

def sha(p):
    h=hashlib.sha256()
    with p.open('rb') as f:
        for b in iter(lambda:f.read(2**20),b''):
            h.update(b)
    return h.hexdigest()

req=read(root/'score.request.json')
out=dict(seed=20261006,inputs=req,launches={},roles={},stages=[],exceptions={})
for name in ['A1','F3','score']:
    out['launches'][name]=read(root/(name+'.launch.json'))
out['A1']=read(root/'A1.primary/A1.json')
out['F3']=read(root/'F3.primary/F3.json')
counts=read(dest/'READ_COUNTS.json')
out['label_reads']=counts['count']
window_set=set(counts['windows'])
assert len(window_set)==counts['count']==2915
for role in ['formal','certificate']:
    folder=dest/role
    if not folder.is_dir():
        out['exceptions'][role]='missing'
        continue
    receipt=read(folder/'RECEIPT.json')
    for key,file in [('actions_sha256','ACTIONS.jsonl'),('windows_sha256','WINDOWS.jsonl')]:
        assert receipt[key]==sha(folder/file)==sha(root/'score.backup'/role/file)
    with (folder/'WINDOWS.jsonl').open() as f:
        ids=[json.loads(row)['window_id'] for row in f]
    assert len(ids)==len(set(ids)) and set(ids)==window_set
    actions=flagged=0
    with (folder/'ACTIONS.jsonl').open() as f:
        for row in f:
            actions+=1
            flagged+=int('"window_residual_exceeded"' in row)
    out['roles'][role]=dict(receipt=receipt,receipt_sha256=sha(folder/'RECEIPT.json'),
                          windows=len(ids),actions=actions,flagged_rows=flagged)
for name in ['FORMAL_RADII_RECEIPT','CERTIFICATE_RADII_RECEIPT','CERTIFICATE_F3']:
    p=dest/(name+'.json')
    if p.is_file():
        out[name]=read(p)
for p in dest.glob('*FAILURE*.json'):
    out['exceptions'][p.name]=read(p)
out['stages']=[json.loads(line) for line in (dest/'ORDER.jsonl').read_text().splitlines()]
print(json.dumps(out,sort_keys=True))

DEC05
