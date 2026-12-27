"""Desktop check of the original transport receipts. No server or research input access."""
from pathlib import Path
import sys,re,json
P=Path(__file__).resolve().parent
sys.path.insert(0,str(P))
from order_return import H,encode,receive,require

MT=P.parents[2]/'cl829_mtr_formal_training_entry/exec/cl1330_mt'
L=MT/'link08prod'
R=MT/'order139r2'
PACKAGE='f103d4e107232e9b6147450159c84213bf0ae628666fd1ab3a82085ae0d09aed'
GRANT='73d7b93c43d9664bfe3ed748991ece5bb5a9a193f44f5992c08b3142dee18f1e'
ISSUE='591c6c1f13047b30968a6f6e9055ba5cf7fa6600e1295c44a1c6b169ee287004'
DISPATCH='52a0f0f3a02bf3d60a95175140ca8607b4580955e2ec95193b40b981a0ecea07'
STATUS='d29b71a1b9684b9b10024185f63b2504593e35018d0900db267fe4c2537d0ecf'
def pinned(p,h):
    b=p.read_bytes()
    require(H(b)==h,p.name)
    return b

def frames(tag,data,receipt,status):
    def f(ext):return L/('order139_'+tag+'.'+ext)
    require(f('cmd').read_bytes()==b'bash --noprofile --norc -s','original shell')
    require(f('input.sha256').read_bytes()==H(data).encode(),'input')
    begin,end,rc=json.loads(pinned(f('status'),status))
    require(begin<=end and rc==0 and not f('err').read_bytes(),'transport')
    return pinned(f('out'),receipt)

def check(seed,tag,receipt,status):
    require(seed in ('07','08') and re.fullmatch('[a-z0-9_]+',tag),'seed/tag')
    grant=pinned(P/'grant139.json',GRANT)
    require(json.loads(grant)['package']==PACKAGE,'grant')
    pins={r.split('  ')[1]:r.split('  ')[0] for r in pinned(R/'FILES',PACKAGE).decode().splitlines()}
    issued=frames('issue',pinned(R/'dispatch139.sh',DISPATCH),ISSUE,STATUS).decode().splitlines()
    require(issued[-5:-3]==[PACKAGE+'  FILES',GRANT+'  grant.json'] and issued[-2]=='SUBMITTED','parent')
    inline=(f"set -eu\ndate -Is\n/usr/bin/python3 -IBS - {seed} {PACKAGE} {GRANT} <<'END'\n".encode()
            +pinned(R/'collect.py',pins['collect.py'])+b"\nEND\ndate -Is\n")
    data=frames('collect'+seed+'_'+tag,inline,receipt,status)
    return receive(data,receipt,grant,GRANT,seed)

if __name__=='__main__':
    print(encode(check(*sys.argv[1:])).decode(),end='')
