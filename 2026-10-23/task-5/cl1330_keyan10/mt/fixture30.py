"""PC temporary root only. Exercise metadata gates up to (not including) the first mkdir."""
import os,sys,tempfile,pathlib,shutil,hashlib,json,socket,types,pwd,traceback,importlib
from unittest.mock import patch
P=pathlib.Path
m=P(__file__).resolve().parents[2]/'cl829_mtr_formal_training_entry/exec/cl1330_mt'
def h(b):return hashlib.sha256(b).hexdigest()
class Boundary(Exception):pass
def test(seed):
 with tempfile.TemporaryDirectory() as td:
  t=P(td); b=t/('MT_CL1330_'+seed); f=b/'exception30';f.mkdir(parents=True)
  old=m/'exception30'
  table=(old/'FILES.tsv').read_bytes()
  assert h(table)=='c6249289aa3a678ca392e5b8b0f8184d9075b2548719b04e625ab6b750050b89'
  for name in ['FILES.tsv']+[s.split('\t')[1] for s in table.decode().splitlines()]:
   shutil.copyfile(old/name,f/name); (f/name).chmod(0o400)
  auth=(m/'issue07.authority').read_bytes()
  assert h(auth)=='bd9b695bc51e120324cf2c15dd631fe5e076ebb7310cd8583a7cf4194c914fbf'
  if seed=='06': auth=(json.dumps(dict(json.loads(auth),scope='06_CAUSE_ONLY',run='synthetic'),sort_keys=True,separators=(',',':'))+'\n').encode()
  (b/'authority.json').write_bytes(auth)
  raw=(f/'dispatch.py').read_bytes()
  ns={'__name__':'fixture','__file__':str(f/'dispatch.py')}
  exec(compile(raw,ns['__file__'],'exec'),ns)
  def path(n):
   return t if n=='/home/thsxw' else P(n)
  ns['Path']=path
  fake='newslab-server139' if seed=='07' else 'newslab-server-241'
  (t/'MT139-CL1311-07-a01').mkdir()
  def mkdir(p,*a,**k):
   if p.parent!=t or not p.name.endswith('.CL1330'):raise AssertionError(p)
   raise Boundary
  def guard(frame,event,arg):
   if event=='call' and frame.f_code.co_name in ('recover','audit') and frame.f_code.co_filename.startswith(td+'/'):
    g=frame.f_globals
    for key,val in list(g.items()):
     if isinstance(val,P) and val.is_absolute() and str(val).startswith('/home/thsxw'):
      g[key]=t/val.relative_to('/home/thsxw')
   return guard
  with patch.object(P,'mkdir',mkdir),patch.object(socket,'gethostname',return_value=fake),patch.object(pwd,'getpwnam',return_value=types.SimpleNamespace(pw_uid=os.getuid())),patch.dict(os.environ,CUDA_VISIBLE_DEVICES=''),patch.object(sys,'argv',['fixture',seed,h(table),h(auth)]),patch.object(sys,'path',list(sys.path)),patch.dict(sys.modules):
   try:
    sys.settrace(guard)
    ns['run']()
   except Boundary:print(seed,'prefix PASS; stopped before output directory and any data entry')
   except Exception:
    traceback.print_exc()
    return False
   finally:sys.settrace(None)
  return True
if __name__=='__main__':
 assert sys.platform=='linux' and sys.flags.isolated and sys.dont_write_bytecode
 import numpy
 print(sys.version,numpy.__version__)
 sys.exit(0 if all([test(s) for s in ('07','06')]) else 1)
