"""Local linkage checks only. Fresh interpreter, no grant, private-root lookup or transport."""
import json,ast,sys
from pathlib import Path
from hashlib import sha256
D=Path(__file__).resolve().parent
T=D.parents[8]
P=D/'work'
def eq(k,v,w):
    print(k,'observed',v,'expected',w,flush=True)
    if type(v)!=type(w) or v!=w:raise ValueError(k)
def read(p,h):
    if p.resolve()!=p:raise ValueError('origin')
    b=p.read_bytes()
    if sha256(b).hexdigest()!=h:raise ValueError('identity '+p.name)
    return b
def reject(k,reason,f):
    try:f()
    except ValueError as ex:state=reason if ex.args==(reason,) else 'other'
    else:state='accepted'
    eq(k,state,reason)
read(Path(__file__),sys.argv[1])
c=json.loads(read(D/'records/control.json','3ab356a269ae67ed9ee96981c7f42abf1a9d7f83744bb2c00cc1127080e8d93a'))
s=json.loads(read(D/'records/software.json','fa7209c35fff632b422dd53c21d4ba31d365a531e0630a0f1363d01c039acdb4'))
v=c['files']
raw={k:read(P/t,h) for k,(t,h) in v.items()}
eq('all submitted files',len(raw),31)
eq('common keys',all(v[k]==r for k,r in s['files'].items()),True)
eq('roles',len(c['roles']),25)
for name,h in c['roles']:read(T/name,h)
def path(k):return P/v[k][0]
sys.path.insert(0,str(path('binding_30a.py').parent))
import binding_30a as b,dt_terms_30a as t
p=b.port
sys.path.insert(0,str(P/'install_ready'))
import issue_o_r2 as first
first.z.flags()
eq('first and second PC origin',all(Path(obj.__file__)==path(k+'.py') for k,obj in
    [('binding_30a',b),('dt_terms_30a',t),('port_30a',p),('issue_o_r2',first),('contact_o',first.z),
     ('launch_dense',p.dt.e),('render_n',p.dt.r)]),True)
eq('port anchors',t.ENTRY==b.ENTRY==v['port_30a.py'][1] and t.FILES==b.FILES==v['software_p.json'][1],True)
eq('issuer anchors',s['issuer']==p.dt.bridge.SW_ISSUER==v['issue_o_r2.py'][1] and s['contact']==first.ENTRY,True)
eq('unbroken custody',first.j is p.j is p.dt.bridge.j and first.z is p.z and first.j.PIN==s['request'],True)
eq('new operator roles',first.z.KEY==p.j.key(1,'P12_DT_INSTALL_30A01','software') and
    b.KEY==p.dt.outgoing(p.j.key(2,'P12_DT_30A01','control-supervise'))==p.EXPECTED and
    first.j.DOMAIN=='P12_DT_30A_AUDIT01',True)
eq('new scope',first.DOC=='INSTALL_ACCESS_DT30A1_r2.md' and p.PAGE=='DT_CONTROL_ACCESS_30A1.md',True)
eq('no grant',p.dt.bridge.ORDER is None and p.dt.bridge.PROOF is None,True)
eq('no control installed',b'CONTROL.json' not in raw['install_o.py.in'] and b'P12_DT_30A01' in raw['tree_o.py'],True)
eq('validation of private request precedes foreground',raw['port_30a.py'].count(b'subprocess.run('),1)
eq('original interpreter',p.dt.r.PYTHON==t.STATION_PYTHON,True)
template=p.dt.model()
eq('no template authorization',template['grant'] is template['interpreter'] is template['generation'] is None,True)
for role,member in [('entry','launch_dense.py'),('meter','meter_r3.py'),('batch','batch_n.py')]:
    eq('updated '+role,template[role]==v[member][1],True)
eq('literals in entry',p.dt.e.METER==template['meter'] and p.dt.e.BATCH==template['batch'] and
    p.dt.e.BASIS==template['basis'] and p.dt.e.SOURCE==template['source'],True)
eq('meter updates only necessary roles',v['read_joint.py'][1].encode() in raw['meter_r3.py'] and
   v['meter_r3.py'][1].encode() in raw['batch_n.py'],True)
eq('call instruction',p.dt.r.ENTRY==template['entry'] and b'--help >/dev/null 2>&1' in raw['render_n.py'],True)
eq('new batch binds',json.loads(raw['REQUEST_DENSE_ENTRY_29N.json'])['body']==[
        path('REQUEST_DENSE_BATCH_29N.json').relative_to(T).as_posix(),v['REQUEST_DENSE_BATCH_29N.json'][1]],True)
eq('same classes and roles',len(set(p.dt.e.ROLES))==len(p.dt.e.ROLES)==12,True)
eq('slot field','DT30A1_SLOT DenseTNT control-supervise P12_DT_30A01 P12_DT_30A_AUDIT01 2 172800'==b.SLOT_PREFIX,True)
# Test only format parsers. Message is deliberately obsolete and cannot be used as an operating grant.
span='2001-01-01T00:00:00+08:00 2001-01-01T00:00:01+08:00'
def parse(tag):
    m=('TEST ONLY EXPIRED\n'+tag+' '+span+'\n'+b.CODE_LINE+'\n').encode()
    h=sha256(m).hexdigest()
    z=('TEST ONLY EXPIRED\ndraft sha256 after fill: '+h+'\nRESULT: PASS\n').encode()
    return p.slot(dict(doc=m,proof=z,order_pin=h,proof_pin=sha256(z).hexdigest(),
                  entry_pin=b.ENTRY,annex_pin='a'*64,ack_pin='b'*64,request_pin='c'*64))
l,h=parse(b.SLOT_PREFIX)
eq('known grammar and expired',h-l==10**9 and h<1100000000*10**9,True)
reject('spent operation name','business',lambda:parse(b.SLOT_PREFIX.replace('P12_DT_30A01','P12_DT_29Q05')))
reject('incorrect audit name','business',lambda:parse(b.SLOT_PREFIX.replace('P12_DT_30A_AUDIT01','P12_DT_29Q_AUDIT05')))
args=dict(frsize=4096,extra_bytes=32<<20,extra_nodes=32,ceiling_bytes=64<<20,ceiling_nodes=64,
          resources=dict(scratch=64<<20,inodes=64,quota=64<<20,free_bytes=128<<20,free_inodes=128),control_bytes=4096)
a=p.k.compare(**args)
eq('planning check',a['fit'] and a['cost']==(42995712,42) and a['reserved']==(67108864,64)
   and [a['margins'][k][1] for k in ('before_control','worker_lower_margin')]==[63,29],True)
args['resources']['free_inodes']=64
eq('uncovered start refuses',p.k.compare(**args)['fit'],False)
eq('business still unapproved',p.dt.bridge.ORDER is None and p.dt.bridge.PROOF is None,True)
print('PC JOIN ONLY. NO ISSUE, NEW PRIVATE READ OR RESERVATION.')
