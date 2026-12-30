from pathlib import Path
from hashlib import sha256
import difflib,ast
D=Path(__file__).resolve().parent
def eq(x,y):
    print('observed',x,'expected',y)
    if x!=y:raise ValueError('stop')
def h(p):return sha256(p.read_bytes()).hexdigest()
s=D/'HANDOFF_ND_29P.md'
r=D/'CLAIMS_HANDOFF_ND_29P.txt'
d=D/'HANDOFF_ND_29P_r2.md'
f=D/'records/29p.diff'
a=Path(str(s)+'.nowfill')
b=Path(str(d)+'.nowfill')
eq(h(s),'5a89d14c6f64261ac60ca32caacbd5ae441cabc55b1b832c1295e4cf2e87aa45')
eq(h(r),'30be26ead5e83ddbeb8e8ea3e1b51bf6210c1985e7403e3acb8391075298dc28')
eq(h(D/'records/gate.txt'),'11b293a21b788054e094ae7c298701bd7a767dbb31f50f48c3eafe7dd9ff550a')
eq(h(D/'owner_p.py'),'09170a423a17b16e11e3c6c8c8cc8c81d3c489299069e99b96e8f6d32564c00a')
old=s.read_bytes().decode().splitlines(True)
eq(r.read_text(encoding='utf8').splitlines()[-4:],['flags: 2']+['line %d: expectation without claim tag: '%i+old[i-1].strip() for i in (18,20)]+['RESULT: REFUSE'])
eq(a.read_text(encoding='utf8').splitlines()==['4\t'+old[3].rstrip()],True)
new=old.copy()
for i,c in [(18,'独核端按原锁及可信构造生成预期 [C1606][C710][C1228][C1247]'),(20,'核五项版本、长度和上限 [C1606][C1575]')]:
    new[i-1]=old[i-1].replace('\n','  # '+c+'\n')
def syntax(x):return ast.dump(ast.parse(''.join(x).split(chr(96)*3+'python\n')[1].split(chr(96)*3)[0]))
eq(syntax(old)==syntax(new),True)
eq(any(p.exists() for p in (d,b,f,D/'CLAIMS_HANDOFF_ND_29P_r2.txt')),False)
for p,data in [(d,''.join(new).encode()),(b,a.read_bytes()),(f,''.join(difflib.unified_diff(old,new,s.name,d.name,n=0)).encode())]:
    with p.open('xb') as out:out.write(data)
eq(h(a),h(b))
eq(d.read_bytes()==''.join(new).encode(),True)
eq([i for i,(x,y) in enumerate(zip(old,new),1) if x!=y],[18,20])
print('diff',h(f))
print('new',h(d))
print('RESULT: PASS')
