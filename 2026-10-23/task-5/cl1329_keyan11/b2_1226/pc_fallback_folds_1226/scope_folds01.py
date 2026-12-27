from pathlib import Path
import hashlib
D=Path(__file__).resolve().parent
T=D.parents[2]
A=T/'cl_mainline_coord_resume_20261226/takeover'
def ck(k,x,y):
    print(k,'observed',x,'expected',y,flush=True)
    if x!=y: raise SystemExit(1)
def read(p,h):
    ck('present '+str(p.relative_to(T)),p.is_file(),True)
    b=p.read_bytes()
    ck(p.name,hashlib.sha256(b).hexdigest(),h)
    return b.decode('utf-8-sig').splitlines()
def pair(p,h,c,suffix=''):
    r=read(p.with_name('CLAIMS_'+p.stem+suffix+'.txt'),c)
    ck('tail',r[-1],'RESULT: PASS')
    ck('binding',r[1],'draft sha256 after fill: '+h)
    return read(p,h)
doc=pair(A/'CORRECTION_AND_PREP_FALLBACK_SUPP02_20261226.md','ab006ab2d41b2d41e5c3b29b81d3b09c419dd610d3c138484dece24dd44f7901','179f3ddfa779b68413f72c5a8b96b0b5dfa1bdd3026b288a0f74ddfd5fbebf75')
pins={k:(T/p[3:],h) for k,_,p,h in (s.split(' | ') for s in doc if ' | sha | ' in s)}
keys='C01 C02 C117 C130 C131 C137 C138 C151 C152 C153 C159 C160 C162 C168 C169 C17 C18 C19 C201 C202 C205 C206 C207 C28 C29 C44'.split()
checked={k:read(*pins[k]) for k in keys}
print('selected',len(checked))
for k in keys: print('PIN',k,'| sha | T5'+chr(92)+str(pins[k][0].relative_to(T)),'|',pins[k][1])
for x,y in [('C01','C02'),('C130','C131'),('C137','C138'),('C159','C160'),('C168','C169'),('C201','C202'),('C206','C207'),('C28','C29')]:
    ck(y+' tail',checked[y][-1],'RESULT: PASS')
    ck(y+' bound',checked[y][1],'draft sha256 after fill: '+pins[x][1])
for key,lo,hi in [('C201',1,60),('C205',1,12),('C206',1,24),('C168',39,41),('C137',23,27),('C130',20,34),('C28',13,21)]:
    for j,s in enumerate(checked[key],1):
        if s.startswith(chr(96)*3+'claims'):break
        if lo<=j<=hi and s:print(key,j,s)
for k in ('C44','C151','C152','C17','C18','C19'):
    for j,s in enumerate(checked[k],1):
        if any(tag in s for tag in ('def cell','def mtr_fallback','def deliver','def kept','def registered','from fallback','import columns','cg_closed','same_windows(','add_same(','same=dict','C|F0','own=','fold=','folds=','restricted/','def sources','def extract','def read','def load','def run','def fetch','def write_once')):
            print(k,j,s)
print('Static papers and code only. No fixture run.')
