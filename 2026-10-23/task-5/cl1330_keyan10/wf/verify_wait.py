"""Isolated test of two pure scheduling methods only, with synthetic readings and a simulated clock."""
import ast,hashlib,sys
from pathlib import Path as P
from types import SimpleNamespace as NS
def need(ok):
    if not ok:raise ValueError('HOLD')
path=P(__file__).resolve().parents[2]/'wayformer_posttraining_ports/policy31/cl1206_7b/cl1330/cuda_review/adm02'
def check(data,h):need(hashlib.sha256(data).hexdigest()==h)
check((path/'CANDIDATES.sha256').read_bytes(),'559c02be138cfa5af52503143096a4057727eddb2ffbf6e6a3fb003fcdea4c29')
for line in (path/'CANDIDATES.sha256').read_text().splitlines():
    h,n=line.split('  ')
    need(P(n).name==n)
    check((path/n).read_bytes(),h)
src=(path/'entry_adm02.py').read_bytes()
check(src,'effd83fe46e0ef861cee53ca6123e0f784adc5b03b83bbab6b751d1272903fd4')
site=next(c for c in ast.parse(src).body if isinstance(c,ast.ClassDef) and c.name=='Site')
methods=[f for f in site.body if getattr(f,'name',None) in ('remaining','wait_room')]
need(len(methods)==2)
G=2**30
limit=16*G
class Clock:
    elapsed=0
    def time(self):return self.elapsed
    def monotonic(self):return self.elapsed
    def time_ns(self):return self.elapsed*10**9
    def sleep(self,n):need(0<n<=15);self.elapsed+=n
def simulate(label,sequence,expected):
    samples=[]
    clock=Clock()
    def current():return sequence[min(len(samples),len(sequence)-1)]
    def gpu(*args,**kwargs):
        return NS(stdout=('0, NVIDIA GeForce RTX 5090, %s\n'%current()[1]).encode())
    def ram():
        val=current()[0]
        samples.append(clock.elapsed)
        return dict(net=val,credit=0,required=limit)
    env=dict(time=clock,subprocess=NS(run=gpu),resource30=ram,need=need)
    exec(compile(ast.Module(methods,type_ignores=[]),'methods','exec'),env)
    subject=NS(t={'expires_s':1800},deadline=1800,armed=False,bad=False,
               live=lambda:need(clock.elapsed<1800),watch=NS(is_alive=lambda:True),
               mods=NS(caller241=NS(RUNTIME={'device_name':'NVIDIA GeForce RTX 5090'})))
    subject.remaining=lambda:env['remaining'](subject)
    passed=[]
    for phase in ('preintent','preconsume'):
        try:r,m,ts=env['wait_room'](subject,phase)
        except ValueError:break
        need(r['net']>=limit and m>=7449 and ts==clock.time_ns())
        passed.append(phase)
    result=len(passed),clock.elapsed
    need(result==expected)
    print(label,result,'observations',len(samples))
ok=limit,7449
low=13897350640,28680
simulate('two checks at threshold',[ok],(2,0))
simulate('preintent wait',[low,ok],(2,15))
simulate('10256 to 10259 then recovery',[(27300232688,32132),low,ok],(2,15))
simulate('GPU wait after first check',[ok,(limit,7448),ok],(2,15))
simulate('no intent before expiry',[low],(0,1770))
simulate('no consumption before expiry',[ok,low],(1,1770))
simulate('fluctuation cannot renew ticket',[low]*117+[ok,low,ok],(1,1770))
print('Only extracted wait_room and remaining. No host, credit, ticket, launcher or production access.')
