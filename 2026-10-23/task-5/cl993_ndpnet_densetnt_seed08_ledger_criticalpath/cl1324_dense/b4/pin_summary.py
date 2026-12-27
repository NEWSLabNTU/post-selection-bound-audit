"""PC only. Take the original authenticated bytes directly. No floating-point or desktop serialization."""
from pathlib import Path
import hashlib,json,sys
D=Path(__file__).resolve().parent
P=D.parents[2]/'cl131_post_seed2_tools/phase_b/ssh_log/9694_10.4.42.241'
def h(b):return hashlib.sha256(b).hexdigest()
def refuse(x):raise ValueError('noninteger')
def unique(pairs):
    d=dict(pairs)
    assert len(pairs)==len(d)
    return d
def parse(b):return json.loads(b,parse_float=refuse,parse_constant=refuse,object_pairs_hook=unique)
def command(args):return h(b''.join(s.encode()+b'\0' for s in args))
assert __debug__
m=parse((P/'meta.json').read_bytes());b=(P/'stdout.txt').read_bytes()
assert m['host']=='10.4.42.241' and m['n']==9694 and m['rc']==0 and m['stdout_sha256']==h(b)
assert m['request_sha256']==h((D/'prepare.sh').read_bytes())=='3ace3c02ababf5c92aa8d469d6b8fd36876b11b45258f3789b3f0d08c657d6a0'
[raw]=[s[9:] for s in b.splitlines() if s.startswith(b'PREPARED ')]
v=parse(raw)
assert json.dumps(v,sort_keys=True,ensure_ascii=False,allow_nan=False).encode()==raw
cfg=(D/'permit.json').read_bytes()
assert h(cfg)==v['authority']=='d12946d118205eae4358c6d3c582fb5286c4e4207b7d57bba1fe73f470063dc9'
for k in ('accepted','review','issue_by','expiry'):assert v[k]==parse(cfg)[k]
root='/home/thsxw/womd_recv_v1/DenseTNT_CL1312_AB'
cmd=['/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python','-I','-B',root+'/code/parent14.py','B4']
assert command(cmd)==v['command'] and command(cmd+[root])==v['parent']
assert (v['pane']+' '+str(v['outer'])).encode() in b.splitlines() and v['pid']!=v['outer']
print(h(raw))
if len(sys.argv)==2:
    assert h(raw)==sys.argv[1]
    with (D/'summary.pin').open('xb') as f:f.write(h(raw).encode())
