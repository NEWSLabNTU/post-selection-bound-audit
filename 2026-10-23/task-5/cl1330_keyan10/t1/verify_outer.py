"""PC only, no host controller, no release or ledger. Import each role in a fresh interpreter."""
from pathlib import Path
import hashlib,sys,tempfile,json,subprocess,ast
D=Path.cwd()/'cl993_ndpnet_densetnt_seed08_ledger_criticalpath/cl1330_dense'
H=lambda b:hashlib.sha256(b).hexdigest()
def verified(n,p):
 b=(D/n).read_bytes()
 assert H(b)==p,n
 return json.loads(b)
inner=verified('FILES.json','0275e89abc463ebf97a8b49cd8b97b1e3f1de4ee28ef422fa1cb53f99406c40f')
outer=verified('outer30.json','25534252d18b0a4a2215f7fb1d56519ea040377cda32c0c9898585a0af570a75')
assert set(outer)=={'admin24.py','dependencies24.py','leg24.py','worker24.py','pc24.py'}
for root,manifest in [('tree',inner),('outer30',outer)]:
 for n,h in manifest.items():
  raw=(D/root/n).read_bytes()
  assert H(raw)==h,n
  if n.endswith('.py'):ast.parse(raw,filename=n)
for host,expected,pin in [('118',29,'2f31c7adde74622e0d43d8073c3e56b0728e50c762bd16deb73ff231cb6bd10c'),
                          ('241',100,'b038ed45ca50cb61ff22e3ee43eab3bbe8dc924bb8a358de26ea973e05b7a12d')]:
 selected={n:h for n,h in outer.items() if n!='pc24.py'}
 selected.update({n:h for n,h in inner.items() if host=='241' or n.startswith('bridge/') or n in ('activation24.py','pair24.py','custody24.py','profile13.py','registry_ab.py','binding14.py','pair_admin.py')})
 assert len(selected)==expected and selected==verified('outer30_'+host+'.json',pin)
 with tempfile.TemporaryDirectory() as t:
  root=Path(t)
  for n,h in selected.items():
   dst=root/n
   dst.parent.mkdir(parents=True,exist_ok=True)
   dst.write_bytes((D/('tree' if n in inner else 'outer30')/n).read_bytes())
  (root/'FILES.json').write_bytes((D/('outer30_'+host+'.json')).read_bytes())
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
