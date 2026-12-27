from context8 import *
import ast,difflib
def putfile(rel,b):
 p=R/rel;p.parent.mkdir(parents=True,exist_ok=True)
 with p.open('xb') as f:f.write(b)
def changed(rel,p,edits):
 a=p.read_text('utf8');b=a
 for old,new in edits:
  assert b.count(old)==1,old
  b=b.replace(old,new)
 putfile(rel,b.encode())
 diff.extend(difflib.unified_diff(a.splitlines(True),b.splitlines(True),p.relative_to(T).as_posix(),rel))
diff=[]
for p in (R6/'readers').glob('*.py'):
 if p.name not in ('main.py','independent.py'):putfile('readers/'+p.name,p.read_bytes())
changed('readers/independent.py',identify('ZQ15'),[
 ("check(np.all(abs(number(observed,(len(v),))-est)<=eps))","check(np.all(abs(number(observed,(len(v),))-est)<=eps))\n    return np.asarray(est,dtype=np.float64)"),
 ("if table is not None:check_train(","if table is not None:ref['W3']=check_train("),
 ("return 'private coincidence check only'","return {k:ref[k] for k in ('C','W1','W2','W4','W3') if k in ref}")])
changed('readers/main.py',identify('OB65'),[
 ('    independent.review(rows,','    z.independent=independent.review(rows,')])
changed('readers/three.py',identify('ZQ18'),[
 ('Pass the pinned CL1306 readers.main module as core.', 'Use this package’s pinned main module as core.'),
 ('from types import SimpleNamespace as NS','from types import SimpleNamespace as NS\nfrom . import dual'),
 ('def compact(z):','def compact(z,n,eps):'),
 ('W3=z.W3,W4=z.W4,placebo=', 'W3=z.W3,W4=z.W4,duals=dual.one(z,n,eps),placebo='),
 ('products[s]=compact(z)','products[s]=compact(z,len(ids),x.tolerance[0])'),
 ('    return NS(internal=report,','    report[\'decomposition\']=dual.summarize(products,report,draws,core.joint.band)\n    return NS(internal=report,')])
putfile('k31/dual1308.py',(R/'readers/dual.py').read_bytes())
changed('k31/main_candidate_CL1308.py',identify('XF00'),[
 ('import r9_input as adapter','import r9_input as adapter\nimport basis1308,dual1308'),
 ('files=[__file__,adapter.__file__','files=[__file__,basis1308.__file__,dual1308.__file__,adapter.__file__'),
 ('    out["extension"]=projected.joint','    out["_private_decomp"]=basis1308.combine(P,out,M,VIEWS[0],draws)\n    out["extension"]=projected.joint'),
 ('    j["receipts"]=receipts','    private_decomp=j.pop("_private_decomp")\n    j["receipts"]=receipts'),
 ('    return j\n','    j["_private_decomp"]=private_decomp\n    return j\n')])
out('readers/ROUTING.diff',''.join(diff))
pins=[('path','sha256','stage')]
for d in ['readers','k31']:
 for p in sorted((R/d).glob('*.py')):
  ast.parse(p.read_bytes())
  pins.append((p.relative_to(R).as_posix(),sha(p),'overlay cl1257_main, rebind before use' if d=='k31' else 'CL1308 package, in-memory only'))
tab('readers/CODE.tsv',pins)
print(len(pins)-1)
