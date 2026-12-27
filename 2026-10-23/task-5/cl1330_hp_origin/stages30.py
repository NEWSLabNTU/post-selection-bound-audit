"""Exercise exact C-E source from entry with synthetic substitutes at dataset and forward boundaries."""
from test30 import *
import textwrap
src=Path(E.__file__).read_text('utf8')
tail=src[src.index("        R.at('check_registered')"):src.index("    finally:\n        pool.close()")]
ns={**vars(E),'np':np,'NS':NS,'loss':loss}
exec('def stages(R,m,pop,sealed,pre,want,provider,acts,extension,desired,scenario):\n'+'''
    W=m.W
    a=R.a
    cfg=dict(design_sha256='x',prelabel={'manifest_sha256':'x'})
    n=pop.n
    y=None
    pool=NS(failures=0,at=0)
    r_idx=[]
    want_ratio={str(s):1 for s in U.SYSTEMS}
    binding1220=None if R.site.disclosure=='OFF' else (tuple(pop.keys),np.arange(n)%3)
    def registered_tables(*args):return globals()['loss'],NS(bound={}),desired
    def descriptive(*args):
        assert R.main_sealed
        return {s:NS(pool=None) for s in U.SYSTEMS},None,loss,loss,{}
    def new_tables(*args):
        assert scenario!='mismatch'
        return {'S_%d-%s'%(k,b):{} for k in W.KS for b in ('N6','S','C-med')}
    def descriptive_tables(*args):return {}
'''+textwrap.indent(textwrap.dedent(tail),'    '),ns)
W.KS=(2,3,5)
pop.day_names=['d']
pre={s:{'acted_%d'%k:np.zeros(n,bool) for k in W.KS} for s in B.g.SEEDS}
sealed[B.g.SEEDS[0]]['actions']['S']['acted']=np.zeros(n,bool)
def trial(branch,case,actual):
 with tempfile.TemporaryDirectory() as td:
  root=Path(td)
  run=E.Run(NS(root=td,mode='standin',config_sha='x'),{})
  run.session=NS(phase='ready')
  run.site=NS(disclosure=branch)
  run.event=lambda *a,**k:None
  def retain(*args):
   assert (root/'RESULTS_MAIN.json').is_file()
   receipt={'write_sha256':h(b'toy'),'readback':False}
   (root/'WRITE_RECEIPT.json').write_bytes(wire(receipt))
   run.session.phase='done'
   return receipt
  def summarize(*args,**kw):
   assert branch=='A' and run.main_sealed
   if case=='optional':raise RuntimeError('synthetic failure')
   return {'synthetic':True}
  ext=NS(summarize=summarize,primary_adapter=lambda *a:None)
  W.ratio=lambda *args:{'theta':0 if case=='donor' else 1}
  try:
   ns['stages'](run,NS(W=W,PA=NS(DELTA=1.),AGG=None),pop,sealed,pre,want,NS(retain=retain,stats=None),acts,ext,actual,case)
  except E.U.CheckStop:
   assert case in ('donor','mismatch')
  except RuntimeError as e:
   assert case=='optional' and str(e)=='synthetic failure'
  else:assert case=='pass'
  if case=='mismatch':
   assert not list(root.iterdir())
   return
  assert run.main_sealed
  for f,pin in json.loads((root/'MAIN_SEAL.json').read_bytes()).items():assert h((root/f).read_bytes())==pin
  desc=root/'RESULTS_DESCRIPTIVE.json'
  assert desc.exists()==(case!='donor')
  if desc.exists():assert 'contribution_mm' in json.loads(desc.read_bytes())
  scene=root/'SCENE_AGGREGATES.json'
  assert scene.exists()==(branch!='OFF' and case=='pass')
  if branch=='C':assert set(json.loads(scene.read_bytes()))=={'coverage'}
for k,v in want.items():
 for s,row in v.items():
  for field in row:
   bad=copy.deepcopy(want);bad[k][s][field]=None
   trial('A','mismatch',bad)
for branch in ('A','C','OFF'):trial(branch,'pass',want)
for case in ('donor','optional'):trial('A',case,want)
print('C-E PASS 24 refusals no output, sealed main preserved after donor/group failure, A dispatch C coverage OFF absent')
import scene,config30
pop.L=np.ones(n,dtype=int)
pop.v0=np.ones(n)
pop.city=['city']*n
groups=(tuple(pop.keys),np.arange(n)%3)
scene_result=scene.summarize(pop,groups,loss,NS(SHOW_W=10,SHOW_D=2),None,registered=want)
assert set(scene_result)=={'coverage'} and sum(x['windows'] for x in scene_result['coverage'])==4817
reject(lambda:scene.summarize(pop,(groups[0][::-1],groups[1]),loss,NS(SHOW_W=10,SHOW_D=2),None,registered=want))
reject(lambda:config30.rebind(b'not the approved config',{},'A'))
for branch in ('q6','q6_off'):
 pins=dict(line.split('\t')[::-1] for line in (D/(branch+'.tsv')).read_text().splitlines())
 assert all(h((D/branch/k).read_bytes())==v for k,v in pins.items())
 assert set(E.U.LABEL_FILES)<=set(pins)
 for name,key in [('scene','PURPOSE'),('make_release','PURPOSE'),('ho_reader','PURPOSE_HELDOUT')]:
  tree=ast.parse((D/branch/(name+'.py')).read_text('utf8'))
  purpose,=[ast.literal_eval(node.value) for node in tree.body if isinstance(node,ast.Assign) and getattr(node.targets[0],'id',None)==key]
  assert purpose==(S.EXTENDED if branch=='q6' else S.BASE)
print('PASS actual A sparse -> coverage only; reordered keys and wrong config refused; both manifests and ticket purposes verified')
