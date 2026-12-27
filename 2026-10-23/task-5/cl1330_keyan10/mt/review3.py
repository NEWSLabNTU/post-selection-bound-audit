from pathlib import Path
from hashlib import sha256
import json,ast
T=Path(__file__).resolve().parents[2]
M=T/'cl829_mtr_formal_training_entry/exec'
R=M/'cl1330_mt/review3'
def sha(p):return sha256(p.read_bytes()).hexdigest()
def check(p,h):
 print(p.name,'actual',sha(p),'expected',h)
 assert sha(p)==h
check(R/'code/FILES.tsv','f32425f12b88a1966919925f979cc94b7098d315ab736f8f42fe233ea5277205')
check(R/'bind_parent.py','19a172ba85d0a6e07223a3e72614388bfbcdfa2a4a08c0d21b0f7eb7d528fdb5')
check(R/'delta.diff','5001354815e7fdd3ba528da6bf223c927a0a83ef9ddb1e8eb857b257cabc3fd0')
base=M/'cl1311_mt241_local_r2/code'
q=R/'code'
changed=[]
seen=set()
for line in (q/'FILES.tsv').read_text().splitlines():
 h,n=line.split('\t')
 assert n not in seen
 seen.add(n)
 check(q/n,h)
 if sha(base/n)!=h:changed.append(n)
print('changes',changed,'expected controller,site')
assert sorted(changed)==['controller.py','site241.py'] and len(seen)==30
assert {p.relative_to(q).as_posix() for p in q.rglob('*') if p.is_file()}==seen|{'FILES.tsv'}
f,=[n for n in ast.parse((q/'site241.py').read_bytes()).body if isinstance(n,ast.FunctionDef) and n.name=='room30']
ns={}
exec(compile(ast.Module(body=[f],type_ignores=[]),'room','exec'),ns)
p=dict(from_ns=10,expires_ns=100,duration_ns=50,host_bytes=5<<30,mode='shared',exclusive=False,
       cpu_io_ok=True,priority_clear=True,peak_mib=8000,margin_mib=1000)
credit=29059829232
for patch,time,gpu,busy,margin,expect in [({},49,9000,True,0,True),({},49,8999,True,0,False),({},50,9000,True,0,False),({},49,9000,True,-1,False),({},49,9000,True,1,True),({'mode':'group_idle','peak_mib':None,'margin_mib':None},20,32133,False,0,True),({'mode':'group_idle','peak_mib':None,'margin_mib':None},20,32133,True,0,False)]:
 got=ns['room30'](dict(p,**patch),time,gpu,busy,(99<<30)-credit+margin,credit,0,94<<30)
 print('actual',got,'expected',expect)
 assert got is expect
for n,h in [(10086,'177b5236a43e97b2b0121a5790b1b9415e85023cd2ddd15007df6589fd7972c6'),(10087,'501b7f2756615260602b5f3ce6c2a470fb76e642c3ce1b3c1b14718a7a167251')]:
 check(T/f'cl131_post_seed2_tools/phase_b/ssh_log/{n}_10.4.42.241/stdout.txt',h)
A=T/'cl1329_keyan11/newnum/a03/r2'
for n in ('grant_a03.json','e9_a03/event/start241.json','e9_a03/event/detach241.json'):
 x=json.loads((A/n).read_bytes())
 print(n,sha(A/n),{k:x[k] for k in ('pid','issued_at','attempt','reserve_ram','expires_ns') if k in x})
print('PASS limited 241 scheduling delta, not a release or a lease for other processes')

check(R.parent/'synthetic3.txt','2a22d2830a1890f2cbf1f4984841027b1d15a1afe296cd1b926b19f5f387d306')
