from pathlib import Path
from hashlib import sha256
D=Path(__file__).resolve().parent
T=D.parents[10]
A=T/'cl_mainline_coord_resume_20261226/takeover'
def eq(k,x,y):
    print(k,'observed',x,'expected',y)
    if x!=y:raise ValueError(k)
def h(p):return sha256(p.read_bytes()).hexdigest()
def read(p):return p.read_text(encoding='utf-8-sig').splitlines()
def pair(p,r):
    eq(p.name,read(r)[-1],'RESULT: PASS')
    eq('fill',read(r)[1],'draft sha256 after fill: '+h(p))
def refs(p,ids):
    lines=read(p)
    for n in ids:
        row,=[s for s in lines if s.startswith('C%d | sha | '%n)]
        path=T/row.split(' | ')[2][3:]
        eq('C%d'%n,h(path),row.split(' | ')[3])
        print(row)
        paths[n]=path
paths={}
a=A/'PRIMARY_RUNWAY_29Q.md'
b=A/'CLAIMS_PRIMARY_RUNWAY_29Q.txt'
eq('order',h(a),'7e0f470dab5cf8f650baf1829bf4bd6364895674c373cc97d9c4704a24ce6d9e')
eq('receipt',h(b),'96e711b694768cd025d1895420c877f20d60fa5aec6fdb26a7c39988247b0f84')
pair(a,b)
refs(a,[7012,7013,7014,7015,7186,7187,7188,7096,7097,7173,7174,7129,7130,7117,7118])
for p,r in [(7186,7187),(7096,7097),(7173,7174),(7129,7130),(7117,7118)]:pair(paths[p],paths[r])
for row in read(paths[7013]):
    name,pin=row.split()
    eq(name,h(Path('C:/Users/12254/.codex/skills')/name/'SKILL.md'),pin)
refs(paths[7173],[1227,1228,1247,1249,1214,1321,4708,4730,4744,4827,4852,6283,6363,4847,4855])
refs(paths[7129],[1606,1575,1211,710,6714,6756,1248,4620,7001,7026])
pair(paths[7001],paths[7026])
eq('interface',h(D/'PORT_Q.txt'),'cc854b74968576c5b2ebb6d9053db2ac8aa9ea8679cd945715f6e144c995a875')
print('RESULT: PASS')
