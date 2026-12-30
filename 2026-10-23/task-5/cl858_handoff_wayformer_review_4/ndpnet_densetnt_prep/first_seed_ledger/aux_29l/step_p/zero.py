from pathlib import Path
from hashlib import sha256
D=Path(__file__).resolve().parent
T=D.parents[4]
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
        row,=[s for s in lines if s.startswith('C%s | sha | '%n)]
        path=T/row.split(' | ')[2][3:]
        eq('C%s'%n,h(path),row.split(' | ')[3])
        print(row)
        paths[n]=path
paths={}
a=A/'AUX_LOCAL_GAPS_29P.md'
b=A/'CLAIMS_AUX_LOCAL_GAPS_29P.txt'
eq('order',h(a),'52056d9b50faed919bdc02ff373f277b635e7d3189100e10a3182bb684b8c164')
eq('receipt',h(b),'a34f849e063f5169bd07c162f37507edf8bed98c0254d7aa3ee2991659671b27')
pair(a,b)
refs(a,[7012,7013,7014,7016,7023,7041,7007,7032])
for p,r in [(7023,7041),(7007,7032)]:pair(paths[p],paths[r])
for row in read(paths[7013]):
    name,pin=row.split()
    eq(name,h(Path('C:/Users/12254/.codex/skills')/name/'SKILL.md'),pin)
refs(paths[7007],[1611,1617,1624,1630,1641,1714,1938,2402,2441,3986,3987,3988,3989,3994,5160,5251,5410,5411])
refs(paths[2402],[1619,1937,2060,2062,2071])
mine=D.parent/'HANDOFF_NDP_29L.md'
eq('prior',h(mine),'dd69362835b334bdc7ca87dd97e35744130fefd5618a8056863bea70cff33a82')
pair(mine,D.parent/'CLAIMS_HANDOFF_NDP_29L.txt')
refs(mine,['05',5123,1939])
print('RESULT: PASS')
