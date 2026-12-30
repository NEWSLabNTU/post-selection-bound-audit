from pathlib import Path
from hashlib import sha256
D=Path(__file__).resolve().parent
T=D.parents[9]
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
a=A/'PRIMARY_CONTACT_29P.md'
b=A/'CLAIMS_PRIMARY_CONTACT_29P.txt'
eq('order',h(a),'dda09333b57c1af86d934317f0d4e930d5737d432f5acce12ef778d0e31c4cd7')
eq('receipt',h(b),'1820c8d0fe00e5294b06ea175ffa328175cd789737fb441bf3e768315898789a')
pair(a,b)
refs(a,[7012,7013,7014,7015,7001,7026,7004,7029,7019,7037,7021,7039])
for p,r in [(7001,7026),(7004,7029),(7019,7037),(7021,7039)]:pair(paths[p],paths[r])
for row in read(paths[7013]):
    name,pin=row.split()
    eq(name,h(Path('C:/Users/12254/.codex/skills')/name/'SKILL.md'),pin)
refs(paths[7001],[710,1211,1214,1227,1228,1247,1248,1249,1321,1575,1577,6250,6340,6363,6429,6655,6676,6696,6714,6754,6756,6283,6626])
refs(paths[7004],[4599,4620,4627,6614])
print('RESULT: PASS')
