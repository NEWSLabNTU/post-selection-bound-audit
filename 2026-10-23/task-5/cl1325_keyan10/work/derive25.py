from base25 import *
import difflib
def one(s,a,b):
 assert s.count(a)==1
 return s.replace(a,b)
out=Y/'dense'
old=t(g(9))
source=ast.parse(t(g(8)))
quote=ast.get_source_segment(t(g(8)),next(k for k in source.body if getattr(k,'name','')=='quote'))
new=one(old,'def reviewed(','''TAIL=7200
'''+quote+'''

def read_ns(value):
    # a02 writes seconds = integer_ns / 1e9. Within the allowed interval,
    # round-trip to its unique ns value. Never round an estimate in seconds.
    need(type(value) in (int,float) and 0<value<=172800)
    ns=round(value*1e9)
    need(ns/1e9==value)
    return ns

def check_budget(budget,t):
    i,g=map(read_ns,(budget['init_seconds'],budget['group_seconds']))
    need(read_ns(t)==read_ns(budget['first_seconds'])==i+g)
    need(type(budget['estimate_seconds']) is int and budget['estimate_seconds']==quote(i,g)<=172800)

def reviewed(''')
new=one(new,'need(budget[\'estimate_seconds\']==math.ceil(267*t/2)+7200<=172800)','check_budget(budget,t)')
put(out/'closed_k6_25.py',new)
# Keep the trusted main, T1 and a02 untouched. Derive only the E9-scoring path.
a=t(g(11))
b=one(a,'    extra=(policies.smoke if short else policies.run)(scenes,actions,targets,speeds,main,r.fit,history,seed=seed)','''    need(not short and name=="DenseTNT","full synthetic E9 only")
    extra=retained_controls(policies,scenes,actions,targets,speeds,main,r.fit,history,seed)''')
p=t(g(12))
import textwrap
def fn(name):
 return ast.get_source_segment(p,next(k for k in ast.parse(p).body if getattr(k,'name','')==name))
first=fn('first').replace('def first(d,','def first_kept(policies,d,').replace('    si =','    core,report,avg,check=policies.core,policies.report,policies.avg,policies.check\n    si =')
first=one(first,'("H_cv", "G_direct", "P_del", "G_rank")','("H_cv",)')
first=one(first,'        if name == "G_direct":\n            add("G_direct_forced", x["forced"])\n','')
first=one(first,'    return out','''    # Preserve the CPU process settings established by the first omitted fit.
    core.setup_torch(cfg)
    return out''')
func=fn('_run').split('    cfg =')[0].replace('def _run(scenes','def retained_controls(policies,scenes').replace('seed, geometry_result, short):','seed):\n    check,tables,second,paired=policies.check,policies.tables,policies.second,policies.paired').replace('geometry_result if geometry_result is not None else fit(', 'fit(')
func+='''    cfg=policies.core.Config()
    return dict(scope="E9 retained controls",seed=int(seed),n=d.n,n_eligible=int(d.repl.sum()),
                first=first_kept(policies,d,lab,seed,cfg,uniform),K1=k1,K2=k2,K7=k7)
'''
b+='\n\n'+first+'\n\n'+func
for s in (new,b):ast.parse(s)
put(out/'k6r3/capture19.py',b)
def delta(a,b,name):
 return ''.join(difflib.unified_diff(a.splitlines(True),b.splitlines(True),'old/'+name,'new/'+name))
put(out/'changes.diff',delta(old,new,'closed_k6_25.py')+delta(a,b,'capture19.py'))
for f in out.rglob('*'):
 if f.is_file():print(f.name,h(f))
