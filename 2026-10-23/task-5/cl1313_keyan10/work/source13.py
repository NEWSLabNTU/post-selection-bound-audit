from c13 import *
import ast,hashlib,sys,inspect
S=X/'wf'
sys.path.insert(0,str(S))
from readers39 import main,three,cl247_core
assert len(main.library().features.REP_NAMES)==36 and len(three.SEEDS)==3
print(sys.version.split()[0],'import OK',len(main.library().features.REP_NAMES),three.SEEDS)
base=T/'cl1308_keyan10/readers'
assert len(list((S/'readers39').glob('*.py')))==27
for f in (S/'readers39').glob('*.py'):
 b=(base/f.name).read_bytes()
 if f.name=='analysis_core.py':b=b.replace(b'external: np.ndarray | None',b'external: "np.ndarray | None"')
 assert f.read_bytes()==b
def func(f,k):
 return ast.dump(next(a for a in ast.parse(t(f)).body if getattr(a,'name',None)==k))
assert func(S/'ingress.py','positive_control')==func(S/'ingress_r3.py','positive_control')
assert func(S/'ingress_r2.py','prelabel')==func(S/'ingress_r3.py','prelabel')
a=[S/k for k in ('ingress_r3.py','paired.py','profile_eval.py','secondary_r2.py')]+sorted((S/'readers39').glob('*.py'))
a+= [D/'wf'/k for k in ('inputs.py','positive_r2.py','artificial_r2.py','paper_r2.py','auxiliary.py','crosscheck.py')]
a+= [p(17),p(21)]+sorted((T/'cl1312_wf_restricted_handoff').glob('*.py'))
for x in a:
 if x.suffix=='.py':compile(t(x),str(x),'exec')
f=S/'SOURCE.tsv'
rows=''.join(h(x)+'\t'+x.relative_to(T).as_posix()+'\n' for x in a)
if not f.exists():f.write_text(rows,encoding='utf8')
assert t(f)==rows
print(len(a),'files. Same reviewed positive_control AST. No synthetic run or real transaction.',h(f))
