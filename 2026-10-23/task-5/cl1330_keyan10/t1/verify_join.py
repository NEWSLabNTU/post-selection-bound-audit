"""PC only, no host controller, no release or ledger. Import each role in a fresh interpreter."""
from pathlib import Path
import hashlib,sys,tempfile,json,subprocess,ast
D=Path.cwd()/'cl993_ndpnet_densetnt_seed08_ledger_criticalpath/cl1330_dense/join30'
H=lambda b:hashlib.sha256(b).hexdigest()
def verified(n,p):
 b=(D/n).read_bytes()
 assert H(b)==p,n
 return json.loads(b)
inner=verified('FILES.json','c1a7f7cf6b420a92119493af257aa0a949d09959864068a48f62873d5f859fd5')
outer=verified('outer30_r2.json','eda33294a258ab7732027bd357c36e9c4294b4bc3a2b075e343be03eee7391ec')
assert set(outer)=={'admin24.py','dependencies24.py','leg24.py','worker24.py','pc24.py','summary30.py'}
for root,manifest in [('tree',inner),('outer30_r2',outer)]:
 for n,h in manifest.items():
  raw=(D/root/n).read_bytes()
  assert H(raw)==h,n
  if n.endswith('.py'):ast.parse(raw,filename=n)
old=json.loads((D.parent/'FILES.json').read_bytes())
assert {k for k in set(inner)|set(old) if old.get(k)!=inner.get(k)}=={'registrar24.py'}
assert (D.parent/'tree/registrar24.py').read_bytes().replace(b'=cfg,main,ident(cfg),main',b'=cfg,ident(cfg),main')==(D/'tree/registrar24.py').read_bytes()
for host,expected,pin in [('118',29,'055b9e19f54d77ba43414daf4362cd39e0e009a826df2fc5d36a0b68c794aa9d'),
                          ('241',101,'6ebf28f63d4a0e39feee51aa4b9a6c37669e80647fda60bff4c185432ffb3aa2')]:
 selected={n:h for n,h in outer.items() if n!='pc24.py' and (host=='241' or n!='summary30.py')}
 selected.update({n:h for n,h in inner.items() if host=='241' or n.startswith('bridge/') or n in ('activation24.py','pair24.py','custody24.py','profile13.py','registry_ab.py','binding14.py','pair_admin.py')})
 assert len(selected)==expected and selected==verified('outer30_r2_'+host+'.json',pin)
 with tempfile.TemporaryDirectory() as t:
  root=Path(t)
  for n,h in selected.items():
   dst=root/n
   dst.parent.mkdir(parents=True,exist_ok=True)
   dst.write_bytes((D/('tree' if n in inner else 'outer30_r2')/n).read_bytes())
  (root/'FILES.json').write_bytes((D/('outer30_r2_'+host+'.json')).read_bytes())
  s="""
import sys,os,json,hashlib,time
from pathlib import Path
root=Path.cwd()
host=sys.argv[1]
sys.path.insert(0,str(root))
import worker24 as w,admin24 as a
assert len(w.verify_tree(root,sys.argv[2]))==int(sys.argv[3])
if host=='241':
 sys.path.insert(0,str(root/'cl436_womd_reader_implementation/k31_cl1027/cl1257_main'))
 import main_candidate_CL1318 as main,paper1309 as paper,same_pass as same
 import summary30 as sm
 import registrar24 as rr,provider24 as prov,entry24 as entry,tables21,gain20,t1_receiver24 as receiver
from bridge import parent19,site18_pc,reader
import pair24 as pair,custody24 as custody
from registry_ab import folder
from profile13 import pinned
def h(p):return hashlib.sha256(p.read_bytes()).hexdigest()
assert reader.READER==pair.admission.PINS['reader']
assert site18_pc.LINK==h(root/'bridge/link18.py')
if host=='241':
 layout=(root/'LAYOUT.tsv').read_bytes()
 assert h(root/'LINKS.tsv')==pair.LINKS
 assert pair.LAYOUT_T1==entry.LAYOUT==prov.LAYOUT
 assert h(Path(main.__file__))==site18_pc.MAIN==site18_pc.link18.MERGED
 assert h(Path(main.r.__file__))==reader.READER
 assert all(h(root/k)==v for k,v in main.code().items())
 assert all(h(root/(k+'.py'))==v for k,v in rr.PINS.items())
 for _ in range(2):assert callable(entry.bind241(layout,root,main,paper,same,parent19,tables21,gain20))
 print('bind-only main',len(main.code()),'callbacks',len(rr.PINS),'RSS',main.r.cl298_core.RSS_LIMIT_GB)
print(host,'imports',sys.argv[3],'events',len(custody.sequence(host)),'no run')
"""
  subprocess.run([sys.executable,'-IB','-c',s,host,pin,str(expected)],cwd=t,check=True)
print('PASS offline only. No operational credentials, access, offer or grant.')
