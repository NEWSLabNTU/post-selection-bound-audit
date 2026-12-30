from pathlib import Path
from hashlib import sha256
import sys,json,re,ast
def sha(b): return sha256(b).hexdigest()
def check(key,actual,expected):
    print(key, 'observed',actual,'expected',expected,flush=True)
    if type(actual)!=type(expected) or actual!=expected:raise SystemExit(1)
script=Path(__file__)
check("self",sha(script.read_bytes()),sys.argv[1])
pins={
 "5834": [
  "cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/P06_CAPACITY_29N.sh",
  "35daa79d3e2c82f64a0ca081423e09e2d796bc02ef62b87aee3800a3850a3d45"
 ],
 "5904": [
  "cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/judge_count_29n.py",
  "8c2e7bb7e6d3c1a5d9a08a167962cb1d1eed5375ce0c7f2283891bfa5e0fdd81"
 ],
 "5905": [
  "cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/records/judge_count_29n.txt",
  "a3c965be2b428bd65a6e0537ad8a4bc77988b77d9660d2b447725a1b76a8e87c"
 ],
 "5906": [
  "cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/records/exit_second_29n.txt",
  "fa24aaa6530b389e054f451ad4cf773be635b11542e28a39afff41df8a9d8e0d"
 ]
}
v={}
for k,(file,h) in pins.items():
    data=Path(file).read_bytes()
    check("C"+k,sha(data),h)
    v[int(k)]=data.decode('utf-8-sig').replace('\r\n','\n')
def pair(i):
    lines=v[i+1].strip().splitlines()
    check('filled C'+str(i),lines[1],'draft sha256 after fill: '+pins[str(i)][1])
    check('pass C'+str(i),lines[-1],'RESULT: PASS')

for j in []:pair(j)
# Only extract setup of the original artificial trial. No main, no wrapper or test runner.
import ast,types,io,contextlib,stat,ctypes,builtins,textwrap,traceback
box=types.SimpleNamespace
def pc_import(name,*a,**kw):
    if name=='pwd':return box()
    return builtins.__import__(name,*a,**kw)
ns={'__name__':'draft','__builtins__':dict(vars(builtins),__import__=pc_import)}
tree=ast.parse('\n'.join(v[5834].splitlines()[3:-1]))
tree.body.pop()
exec(compile(tree,'candidate','exec'),ns)
trial=v[5904]
part=trial[trial.index('    def mount('):trial.index('    for label,change')]+trial[trial.index('    def trial('):trial.index('        f=io.StringIO()')]
exec(compile(textwrap.dedent(part),'fixture','exec'))
try:
    trial()
    print(type(ns['os']),type(ns['open']))
    if isinstance(ns['os'],box) and ns['open'].__name__=='opened':
        print(ns['collect']())
except Exception:
    print(traceback.format_exc())
check("self after",sha(script.read_bytes()),sys.argv[1])
print("ACCEPTED_CHECK",len(pins))
