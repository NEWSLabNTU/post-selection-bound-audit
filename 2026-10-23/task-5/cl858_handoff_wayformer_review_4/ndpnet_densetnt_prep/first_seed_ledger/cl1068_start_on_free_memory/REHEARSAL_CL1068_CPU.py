import ast, hashlib, importlib.util, json, sys, tempfile
from pathlib import Path
from types import SimpleNamespace
from unittest.mock import patch

d=Path(__file__).resolve().parent
p=d/'WAIT_NDP_NOISE_CL1068_CANDIDATE.py'
src=d.parent/'WAIT_NDP_NOISE_CL1017_36_CANDIDATE.py'
config=Path(sys.argv[1])
cfg=json.loads(config.read_bytes())
s=importlib.util.spec_from_file_location('waiter_candidate',p)
w=importlib.util.module_from_spec(s); s.loader.exec_module(w)
a,b=src.read_bytes(),p.read_bytes()
left=b'    while time.monotonic()<end:'
right=b'    jobs=cfg["seeds"]'
def pair(x):
 cut=x.index(left); end=x.index(right,cut)
 return x[:cut],x[end:]
def check(case,observed,expected):
 print(case,'observed=',observed,'expected=',expected,flush=True)
 assert observed==expected,case
def unchanged(mut): return pair(a)==pair(mut)
check('A4 unchanged byte ranges',unchanged(b),True)
check('A4 single suffix mutation',unchanged(b.replace(b'if rate08<pol["floor08"]:',b'if rate08<=pol["floor08"]:',1)),False)
print('unchanged_prefix_suffix_sha256',*(hashlib.sha256(x).hexdigest() for x in pair(b)))
pol=cfg['parallel']
check('A4 original one-hour threshold',pol['floor08'],12.004447739065975)
check('config exact',hashlib.sha256(config.read_bytes()).hexdigest(),'5e5ea03aa26c669f6d341e49e8ee7ce3d2dc8ee3aa3c9dcb8e006e0419f0f242')
tree=ast.parse(b)
fn=next(x for x in tree.body if isinstance(x,ast.FunctionDef) and x.name=='execute')
handoff=next(x for x in fn.body if isinstance(x,ast.While))
ast.fix_missing_locations(m:=ast.Module(body=[handoff],type_ignores=[]))
pre=compile(m,str(p),'exec')
admit=next(n.test for n in ast.walk(fn) if isinstance(n,ast.If) and 'free - reserved >= model_peak + margin' in ast.unparse(n.test))
admit=compile(ast.Expression(admit),str(p),'eval')
threshold=pol['ledger_proxy_mib']+max(pol['min_margin_mib'],(pol['ledger_proxy_mib']+3)//4)
def admission(free):
 return eval(admit,{},dict(active={},peak=0,free=free,reserved=0,model_peak=pol['ledger_proxy_mib'],margin=threshold-pol['ledger_proxy_mib'],idle=2))
check('A2 first-noise admission boundary',threshold,6380)
check('A2 sufficient memory',admission(6380),True)
check('A2 one MiB lower waits',admission(6379),False)
with tempfile.TemporaryDirectory(prefix='cl1068_cpu_fixture_') as raw:
 r=Path(raw)
 def spec(n,present,good=True):
  x=r/str(n);x.mkdir()
  e=x/'exit'; l=x/'log';j=x/'receipt'
  fields=dict(seed=n,predictions=3299254)
  if present:e.write_text('0\n')
  l.write_text('OK\n')
  j.write_text(json.dumps(dict(fields,predictions=(3299254 if good else 3299253))))
  return dict(exit=e,exit_ok='0',marker='OK',log=l,receipt=j,receipt_fields=fields)
 s07=spec(7,True);s08=spec(8,False)
 def poll(own,finished=False,bad=False,other=True):
  f=r/'8'/'exit'
  if finished:f.write_text('0\n')
  else:f.unlink(missing_ok=True)
  (r/'8'/'receipt').write_text(json.dumps(dict(seed=8,predictions=3299253 if bad else 3299254)))
  mem={pid:5104 for pid in own}
  if other: mem[999]=8746
  timer=iter((0,10))
  ns=dict(cfg=cfg,end=5,s07=s07,s08=s08,pitch=120,worker08=None,
          exact_exit=w.exact_exit,gpu_mem=lambda _:(6380,mem),
          identify=lambda pid,_:pid in own,time=SimpleNamespace(monotonic=lambda:next(timer),sleep=lambda s:None))
  try: exec(pre,ns)
  except AssertionError:return 'REFUSE_BAD_RECEIPT'
  except RuntimeError as e:return str(e)
  return 'admit',ns['worker08']
 check('A1 foreign + one 08',poll([101]),('admit',101))
 check('A1 add one matching PID',poll([101,102]),'handoff expired')
 check('A1 remove one matching PID',poll([]),'handoff expired')
 check('A3 07 and 08 valid; no matching PID',poll([],True),('admit',None))
 check('A3 single receipt field wrong',poll([],True,True),'REFUSE_BAD_RECEIPT')
 jobs=[dict(seed=x) for x in (6,7,8)]
 states={(x,s):dict(next=0,count=1,passed=False) for x in (6,7,8) for s in ('zero','positive')}
 picked=[]
 for _ in jobs:
  j,s,x=w.next_block(jobs,{i:True for i in (6,7,8)},states);picked.append(j['seed']);x['next']+=1
 check('A3 all three seeds eligible after 08',picked,[6,7,8])
 token=r/'STARTED'
 w.exclusive(token,{'release_sha256':'fixture'})
 check('A5 absent start token admits one claim',json.loads(token.read_text())['release_sha256'],'fixture')
 try:w.exclusive(token,{'release_sha256':'duplicate'})
 except FileExistsError:check('A5 existing token refuses duplicate',json.loads(token.read_text())['release_sha256'],'fixture')
 else:raise AssertionError('existing start token was overwritten')
with patch.object(w.subprocess,'check_output',side_effect=['6380\n','101, 5104\n999, 8746\n']):
 check('A6 process table includes foreign row',w.gpu_mem('fixture'),(6380,{101:5104,999:8746}))
print('CL1068_CPU_REHEARSAL_PASS')
