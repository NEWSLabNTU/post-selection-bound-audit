"""Extract only mathematical, model-adapter and synthetic accounting functions from reviewed source."""
import zipfile, io, hashlib, ast, pathlib, re
root=pathlib.Path(__file__).resolve().parent
src=(root.parents[1]/'cl1329_hp_origin/a04/bound24_r2.zip').read_bytes()
assert hashlib.sha256(src).hexdigest()=='0db9c5d4a9bbe1036b69fa68deb4f8874784cb4394b4110b9bd2e70c49ddf280'
z=zipfile.ZipFile(io.BytesIO(zipfile.ZipFile(io.BytesIO(src)).read('cl1312_hp_origin/code_only.zip')))
core='cl1306_keyan10/auto/core/'
def read(n):return z.read(n+'.py').decode()
def part(n,names):
 s=read(n)
 return '\n'.join(ast.get_source_segment(s,f) for f in ast.parse(s).body if getattr(f,'name',None) in names.split())+'\n'
imp='import numpy as np, math, hashlib, json\n'
files={}
files['C']=imp+'K=14\nSCORE_FRAMES=30\nA_S0,A_DEL,A_REP=0,1,2\n'+part('cl240_core','ade_mm gains top1_xy')
files['P']=imp+'from . import C\n'+part('cl243_core','dhat best_first')
files['M']=imp+'from . import C,P\nK_MAX=5\nKS=(2,3,5)\nSCORE_FRAMES=30\n'+part('cl1005_core','swap_oi combo_key combo_ids build_combo greedy prefix gain_at')
files['K9']=imp+'from . import C,P\n'+part('cl259_core','n6_inner n6_corr pick_dhat')
files['Q']=imp+'SCORE=30\nFRAMES_123=(9,19,29)\n'+part('cl244_core','s0_summary')
files['ACT']=imp+'HandoffError=ValueError\n'+part('actions','ridge cmed')
files['W']=imp+'from . import C,M,K9\nCheckStop=ValueError\nKS=M.KS\nKALL=(1,)+KS\nFLIPS=(None,"baseline","error","displacement","scorer")\n'+part('ho_core','all_keys swap_key Decision shifted')
files['common']=imp+'A=15\nK=14\nA_S0,A_DEL,A_REP=0,1,2\n'+read('cl131/common').splitlines()[20]+'\n'+part('cl131/common','InvariantFailed sha256_bytes canonical_json')
files['SEM']=read('cl131/semantics')
files['LED']=imp+'from .common import *\nfrom . import SEM as S\n'+part('cl131/ledger','window_batches actions_for check_window')
files['adapter']=imp+'from .common import InvariantFailed\n'+part('cl131/model_adapter','LabelFreeAutoBot')
for name in ('pair','reducer','observe','transport','bounds','independent','split29','policy'):
 s=read(core+name)
 if name=='policy':
  s=s.replace('from .fields import DECISION','\n'.join(read(core+'fields').splitlines()[6:9]))
  s=s.replace('3139908','156').replace('def policy(', 'EXPECTED={s:(3,1,3,1) for s in EXPECTED}\ndef policy(')
 files[name]=s.replace('4817','2').replace('4081','1').replace('14451','6')
s=read('cl1307_keyan10/hp/receipt').replace('from cl1306_keyan10.auto.core','from .').replace('from ..','from .')
s=s.replace('HP07-a04','SYNTHETIC_ONLY').replace('4817','2').replace('3139908','156')
files['receipt']=s
files['__init__']=(root/'combo05.py').read_text(encoding='utf8')
with zipfile.ZipFile(root/'combo05.zip','w',zipfile.ZIP_DEFLATED) as out:
 for name,s in sorted(files.items()):
  compile(s,name,'exec')
  info=zipfile.ZipInfo('combo05/'+name+'.py')
  out.writestr(info,s.encode(),compress_type=zipfile.ZIP_DEFLATED)


