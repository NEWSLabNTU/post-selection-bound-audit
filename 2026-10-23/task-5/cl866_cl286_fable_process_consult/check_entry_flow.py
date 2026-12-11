"""Execute exact S9 top-level orchestration with inert boundaries, not a full-chain rehearsal.
Path creation, SSH, child invocation and authority are mocked. Actual selector/prior reads
were checked separately. This tests wiring/order and prior-result blocking only.
"""
from pathlib import Path
import ast,contextlib,copy,io,json,os,sys,types
T=Path(__file__).resolve().parent.parent;O=Path(__file__).resolve().parent
S=T/'cl286_noise_controls_execution/c849/s9_ack_contract_01'
sys.dont_write_bytecode=True;sys.path.insert(0,str(S))
import driver_contract as dc
info=[json.loads(l[len('P14_PREPARED '):]) for l in (dc.S7/'ssh_records_retry_01/03_prepare_once.stdout.txt').read_text().splitlines() if l.startswith('P14_PREPARED ')]
class FP:
    def __init__(self,s):self.s=str(s)
    def __truediv__(self,x):return FP(self.s+'/'+str(x))
    def __str__(self):return self.s
    def resolve(self):return self
    def mkdir(self,*a,**k):trace.append(['mkdir',self.s])
    def read_bytes(self):return b'prior log' if self.s.startswith('OLD/') else b'read-only probe'
    def is_file(self):return True
def run(block=None):
    global trace;trace=[]
    class D:
        def sha(self,p):return 'remote approval hash'
        def gate(self,p,starting=False):trace.append(['gate']);return {},{}
        def prepared_records(self):return copy.deepcopy(info)
        def load(self,p):return info[0] if str(p).endswith('PREPARED.json') else {'passed':str(p).split('/')[-2]!=block}
        def ssh_argv(self,plan):return ['SSH_STUB']
        def remote_command(self,plan,key,path):return path
        def run_saved(self,argv,label,rec,input_bytes=None):trace.append(['run',label,argv,input_bytes is not None])
        def check_fresh(self):trace.append(['check_fresh'])
        def local_case(self,item,plan,a):trace.append(['local_case',item['case']])
        def save(self,p,value):trace.append(['save',str(p),value])
    parser=types.SimpleNamespace(add_argument=lambda *a,**k:None,parse_args=lambda:types.SimpleNamespace(future_authorization=FP('FUTURE'),future_authorization_sha='f'*64))
    env=dict(argparse=types.SimpleNamespace(ArgumentParser=lambda:parser),Path=FP,os=types.SimpleNamespace(environ={}),sys=types.SimpleNamespace(executable='PYTHON_STUB'),d=D(),HERE=FP('HERE'),OLD=FP('OLD'),S7=FP('S7'),S8=FP('S8'),CASES=dc.CASES,need=dc.need,read_prior=lambda:{'stub':'prior'})
    node=next(n for n in ast.parse((S/'continuation_entry.py').read_bytes()).body if getattr(n,'name',None)=='main')
    exec(compile(ast.Module(body=[node],type_ignores=[]),'<unchanged entry main>','exec'),env)
    error=None
    try:env['main']()
    except Exception as e:error=type(e).__name__+': '+str(e)
    return copy.deepcopy(trace),error
positive,error=run();assert error is None,error
labels=[x[1] for x in positive if x[0]=='run'];assert labels==['00_nvidia_smi','01_current_readback']+list(dc.CASES)
created=[x[1] for x in positive if x[0]=='local_case'];assert created==list(dc.CASES[1:-1])
assert next(i for i,x in enumerate(positive) if x[0]=='check_fresh')<next(i for i,x in enumerate(positive) if x[:2]==['run','F4a'])
blocked,error=run('F4a');assert error=='ValueError: prior case not accepted'
assert [x[1] for x in blocked if x[0]=='run']==['00_nvidia_smi','01_current_readback','F4a']
data=dict(passed=True,source=str(S/'continuation_entry.py'),scope=__doc__,positive=positive,blocked=blocked,blocked_error=error)
with (O/'records/ENTRY_FLOW.json').open('x',encoding='utf8') as f:json.dump(data,f,ensure_ascii=False,indent=2)
print(json.dumps(dict(passed=True,run_order=labels,new_local_cases=created,blocked_error=error)))
