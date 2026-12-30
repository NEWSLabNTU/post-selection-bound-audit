from pathlib import Path
from hashlib import sha256
D=Path(__file__).resolve().parent
T=D.parents[13]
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
a=A/'PRIMARY_ASSEMBLY_29Q.md'
b=A/'CLAIMS_PRIMARY_ASSEMBLY_29Q.txt'
eq('order',h(a),'dc1a3ca99df1510bb4f46e10c0ae3f44efb33641c4209ec1e770deaec375e2ee')
eq('receipt',h(b),'e99287d880c67f0daf88fd670ed5f37889dd53e40a9150ad737822e189188af9')
pair(a,b)
refs(a,[7012,7013,7014,7015,7560,7561,7563,7564,7296,7297,7542,7543,7544,7545,7546,7547,7548])
for p,r in [(7560,7561),(7563,7564),(7296,7297),(7542,7543),(7545,7546)]:pair(paths[p],paths[r])
for row in read(paths[7013]):
    name,pin=row.split()
    eq(name,h(Path('C:/Users/12254/.codex/skills')/name/'SKILL.md'),pin)
refs(paths[7563],[3895,6425,6462])
refs(paths[6425],[1229,1248])
refs(paths[7560],[1504])
refs(paths[7542],[7405,7406,7411,7310,7307,7308,7261,6756,1606,710,4620])
refs(paths[7545],[5110,5113,5114,1211,1575,6714,7268,7269,7309,4708,6676])
for k in (6458,6485):
    row,=[x for x in read(paths[7563]) if x.startswith('C%d | exec | '%k)]
    p=T/row.split(' | ')[2][3:]
    eq(p.name,h(p),row.split(' | ')[3])
    if k==6485:eq('same hold',p,paths[1229])
    else:print(row.replace(' | exec | ',' | sha | '))
for token in ('post-identity','request-after','wrapper-after','held-chain-stable'):
    eq(token,token+' observed=True expected=True' in read(paths[1504]),True)
eq('SW01',any('已交还' in x and '内外零退' in x for x in read(paths[7560])),True)
roles=[s.split('\t')[0] for s in read(paths[1248])[1:]]
eq('scope',roles,['native','cache','features']+[r+'/'+k for k in ('20261006','20261007','20261008') for r in ('manifest','stream')])
eq('status',read(paths[1248])[0].split('\t')[-1],'before_first_open_unissued')
print('RESULT: PASS')
