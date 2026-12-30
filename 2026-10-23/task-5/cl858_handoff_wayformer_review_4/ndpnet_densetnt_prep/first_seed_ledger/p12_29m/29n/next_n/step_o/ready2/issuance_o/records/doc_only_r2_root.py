from pathlib import Path
from hashlib import sha256
import sys
D=Path(__file__).resolve().parent.parent
T=D.parents[8]
A=T/'cl_mainline_coord_resume_20261226/takeover'
def eq(k,x,y):
    print(k,'observed',x,'expected',y)
    if x!=y:raise ValueError(k)
def h(p):return sha256(p.read_bytes()).hexdigest()
src=D/'HANDOFF_ND_KIT.md'
prev=D/'CLAIMS_HANDOFF_ND_KIT.txt'
dst=D/'HANDOFF_ND_KIT_r2.md'
side=Path(str(src)+'.nowfill')
twin=Path(str(dst)+'.nowfill')
order=A/'P12_ND_ORIGINAL_KIT_29O.md'
receipt=A/'CLAIMS_P12_ND_ORIGINAL_KIT_29O.txt'
eq('dispatch receipt',h(receipt),'8cba639f3c6c489490ccc0d6640a0d4c99b38e4a9ab7b39a3086861944a6c483')
eq('dispatch',h(order),'f58e97f7b918c26d284e2c517f5d90d2197a2ae2678b2760c67f6f6ced2380b3')
r=receipt.read_text(encoding='utf8').splitlines()
eq('fill',r[1],'draft sha256 after fill: '+h(order))
eq('order pass',r[-1],'RESULT: PASS')
eq('v4',h(T/'cl635_skills_release_active/DISPATCH_CHECK_DISCIPLINE_v4.md'),'32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd')
eq('old',h(src),'0bd3c677da8fb4f32bb84b5b78fdedb6eb622e75dd25791c4271c461e826fe85')
eq('old receipt',h(prev),'536d5a2c4bd842fa3c0a459c3fd2dda1ff62daaadbba9892cf86bafc4421b7aa')
eq('old raw',h(D/'records/gate_kit.txt'),'8dbc2555793af26bab3519ab4ceef2185b9562de80aebedfd2e724ea018fcb4c')
old=b'# Separate original target, only within its externally authorized one-use operation.'
lines=src.read_bytes().splitlines(keepends=True)
eq('comment',lines[21].rstrip(b'\r\n'),old)
eq('reason',prev.read_text(encoding='utf8').splitlines()[-3:],['flags: 1','line 22: expectation without claim tag: '+old.decode(),'RESULT: REFUSE'])
eq('original fill intact',side.read_text(encoding='utf8').splitlines(),['4\t'+lines[3].decode().rstrip('\r\n')])
new=b'# Separate original target. Installation requires a later one-use order and must not run now [C1570][C1228].'
lines[21]=lines[21].replace(old,new)
if sys.argv[1]=='write':
    eq('new only',any(p.exists() for p in (dst,twin,D/'CLAIMS_HANDOFF_ND_KIT_r2.txt')),False)
    with dst.open('xb') as f:f.write(b''.join(lines))
    with twin.open('xb') as f:f.write(side.read_bytes())
eq('fill provenance',h(twin),h(side))
eq('exact bytes',dst.read_bytes()==b''.join(lines),True)
eq('changed lines',[i for i,(x,y) in enumerate(zip(src.read_bytes().splitlines(),dst.read_bytes().splitlines()),1) if x!=y],[22])
print('before',old.decode())
print('after',new.decode())
print('revision',h(dst))
print('RESULT: PASS')
