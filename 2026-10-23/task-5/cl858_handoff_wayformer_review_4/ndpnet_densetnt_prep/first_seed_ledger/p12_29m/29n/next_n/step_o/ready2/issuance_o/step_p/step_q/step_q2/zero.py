from pathlib import Path
from hashlib import sha256
D=Path(__file__).resolve().parent
T=D.parents[11]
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
a=A/'JOINT_LIVE_SOURCES_29Q.md'
b=A/'CLAIMS_JOINT_LIVE_SOURCES_29Q.txt'
eq('order',h(a),'2e20834dc08c465aca24c6e27d41f02a0069e8e487cd42c1c3ce0bdf0ebb8d0a')
eq('receipt',h(b),'5d4bdfad336777bc3bd0b7358338c99504296f9bc6f690327721d8748d7f3f22')
pair(a,b)
refs(a,[7012,7013,7014,7015,7230,7231,7261,7262,7268,7269,7270,7271,7272,7193,7194])
for p,r in [(7230,7231),(7271,7272),(7193,7194)]:pair(paths[p],paths[r])
for row in read(paths[7013]):
    name,pin=row.split()
    eq(name,h(Path('C:/Users/12254/.codex/skills')/name/'SKILL.md'),pin)
refs(paths[7230],[7306,7307,7308,7309,7310,1211,1214,1575,6714,1606,710,4708,4847,6283,6756,4620,1248])
refs(paths[7271],[4781,4784])
eq('pair-client',paths[4781],paths[7268])
eq('pair-parent',paths[4784],paths[7269])
bill=read(paths[1211])
eq('ordinary',sum(r.startswith('software\\t'.replace('\\t','\t')) for r in bill),55)
eq('software.py in bill',any(r.split('\t')[2].endswith('/software.py') for r in bill),False)
print('RESULT: PASS')
