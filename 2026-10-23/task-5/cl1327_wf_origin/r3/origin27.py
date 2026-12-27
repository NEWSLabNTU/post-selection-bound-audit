"""Build the PC-only operator delta. Only assembled inputs, no candidate imports."""
from pathlib import Path
import ast,difflib,hashlib,json
D=Path(__file__).resolve().parent
T=D.parent.parent
C=T/'cl1326_wf_origin/C2'
CPU=T/'cl1326_keyan10/firstC/wf24/control24.py'
OLD='4de6718b484deb0579b22f6aa2b05002d1ef049d30a4e264b76fcf1e583c634d'
EV='24b1c2cd41f3004003ef15553f788e7b6903a36a797cd0a3a94e80dd8096ff6c'
DEC='afd97ca3a3961f0e272319da0f51aabdc3a4dd8d42f7ea1d4a2b305173a5ef53'
OWNER='e7a3a04b8517b701d4027cd45fd2eb76caec3c7364cde0385a6f1d3cb3b953d8'
CLAIMS='a290c8dc9eef2fda56c20c33c4b78ca306cd17f6280465a48db0e99015c370a6'
def need(x):
    if not x:raise ValueError('hold')
def sha(x):return hashlib.sha256(x).hexdigest()
def load(p,h):
    x=p.read_bytes()
    need(sha(x)==h)
    return x
def put(p,x):
    p.parent.mkdir(exist_ok=True,parents=True)
    with p.open('xb') as f:need(f.write(x)==len(x))
    need(p.read_bytes()==x)
    print(p.name,sha(x))
def one(x,a,b):
    need(x.count(a)==1)
    return x.replace(a,b)
def wire(d):return (json.dumps(d,sort_keys=True,separators=(',',':'))+'\n').encode()
def delta(a,b,n):return ''.join(difflib.unified_diff(a.decode().splitlines(True),b.decode().splitlines(True),'C2/'+n,'27/'+n))
def original():
    pins=json.loads(load(C/'LAYOUT.json',OLD))
    src={k:load(C/k,v) for k,v in pins.items()}
    src['receipt26.src']=load(C/'receipt26.src','1f202188fcc427af851540761b08382d8b19af528eae7fe94071c317771a1068')
    src['control24.py']=load(CPU,'6d6294b81a5aa06d657d8013bae098b4ecc268a349faba74586766333baf4ccb')
    return src
def bridge(src):
    x=one(src,"ROOT=HOME/'WF_COORD26C'","ROOT=HOME/'WF_COORD27R'")
    x=one(x,"target=RUN+'-coord26c'","target=RUN+'-coord27'")
    x=one(x,"    row=display(target+':')","""    # Parent must already have established the permitted cause of C2's exit.
    # No authority from time alone. Corroborate physical pane and original pins.
    prior_c=display('%3')
    need(prior_c[:7]==[RUN+'-coord26c','3289404','1','1','1',server,'%3'])
    need(prior_c[7]=='47' and not os.path.lexists('/proc/3289404'))
    m.exact(HOME/'WF_COORD26C'/'LAYOUT.json','"""+OLD+"""')
    m.exact(HOME/'WF_COORD26C'/'event26.json','"""+EV+"""')
    row=display(target+':')""")
    x=one(x,"not in ('%0','%1','%2')","not in ('%0','%1','%2','%3')")
    x=one(x,"    need(authenticate('WF-O',anchor,decision,records.copy()) is True)\n    allocpin", """    # Same approved run, ledger, entry and 4h work budget. Only the order window changes.
    need(d['budget']['seconds']==14400 and d['seconds']['gap']>=14400)
    need(json.loads(records['custody'])['extension']=='"""+OWNER+"""')
    need(authenticate('WF-O',anchor,decision,records.copy()) is True)
    allocpin""")
    return x
def first(x):
    x=one(x,"        need(p['layout']=='"+OLD+"' and p['operator_exit']==0 and type(p['operator_exit']) is int)","""        routes={'"""+OLD+"""':('-coord26c','WF_COORD26C'),
                '@LAYOUT27@':('-coord27','WF_COORD27R')}
        suffix,folder=routes[p['layout']]
        need(type(p['operator_exit']) is int and p['operator_exit']==0)
        pinned(HOME/folder/'LAYOUT.json',p['layout'])""")
    x=one(x,"        need(pane['session']==s.RUN+'-coord26c' and pane['pid']==b['leader']['pid'])","""        need(pane['session']==s.RUN+suffix and pane['pid']==b['leader']['pid'])
        need(pane['server']=='503573')
        reg=json.loads(exact(link/'REGISTRAR25'))
        need(reg['mode']=='SHARED_O' and reg['layout']==p['layout']==b['layout'])
        need(reg['authority']==b['decision']==self.hand['authority'] and reg['parent']==pane['pid'])
        need(reg['registration']==b['registration'] and reg['ready']==b['ready'])
        ev=json.loads(pinned(HOME/folder/'event26.json',reg['order']))
        need(ev['layout']==p['layout'] and sha(wire(ev['decision']))==reg['authority'])
        need(ev['decision']['proofs']['order']==self.hand['order']==b['order'])
        if suffix=='-coord26c':
            need(pane['pane']=='%3' and pane['pid']==3289404 and b['leader']['tick']==16066735)
            need(reg['order']=='"""+EV+"""')
        else:
            need(pane['pane'] not in ('%0','%1','%2','%3'))
            need(sole('PREDECESSOR')['pid']==3289404 and sole('PREDECESSOR')['dead']==1)""")
    return x
if __name__=='__main__':
    src=original()
    out={k:v for k,v in src.items() if k not in ('registrar.py','receipt26.src','control24.py')}
    out['bridge26.py']=bridge(src['bridge26.py'].decode()).encode()
    out['server26.py']=one(src['server26.py'],b"(RUN+'-coord26c').encode()",b"(RUN+'-coord27').encode()")
    control=first(src['control24.py'].decode()).encode()
    for n,v in out.items():
        if n.endswith('.py'):ast.parse(v,n)
    ast.parse(control)
    for n,v in out.items():put(D/n,v)
    put(D/'control24.src',control)
    put(D/'PARTIAL9.json',wire({k:sha(v) for k,v in out.items()}))
    put(D/'origin.diff',''.join(delta(src[n],v,n) for n,v in dict(out,**{'control24.py':control}).items() if src[n]!=v).encode())
