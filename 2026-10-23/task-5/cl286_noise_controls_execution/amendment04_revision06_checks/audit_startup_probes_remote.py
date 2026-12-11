"""Real OS probes of the staged audit fixture; no candidate role is invoked."""
from pathlib import Path
import ast,hashlib,json,os,signal,subprocess,sys,time,uuid
root=Path('/home/thsxw/cl131/cl286_rehearsal241_03')
wrapper=root/'audit_exec.startup_fix.py'
python=sys.executable
results=[]
normal="""import json,os,signal,subprocess,sys
assert signal.getsignal(signal.SIGALRM)==signal.SIG_DFL
assert signal.alarm(0)==0
print(json.dumps(dict(pid=os.getpid(),ppid=os.getppid(),session=os.getsid(0),nice=os.getpriority(os.PRIO_PROCESS,0),io_priority=subprocess.check_output(['ionice','-p',str(os.getpid())],text=True).strip(),args=sys.argv[1:],alarm_default=True)))
sys.stderr.write('fixture-stderr-marker\\n')
"""
cases=[('normal',[python,'-B','-c',normal,'literal space','literal-argument'],0),
       ('nonzero',[python,'-B','-c',"import sys;print('exit17-out');sys.stderr.write('exit17-err\\n');sys.exit(17)"],17),
       ('target_sigalrm',[python,'-B','-c','import os,signal;os.kill(os.getpid(),signal.SIGALRM)'],242)]
for name,target,expected in cases:
    start=time.monotonic()
    process=subprocess.Popen([python,'-B',str(wrapper)]+target,stdout=subprocess.PIPE,stderr=subprocess.PIPE)
    out,err=process.communicate(timeout=45)
    assert process.returncode==expected,(name,process.returncode,err)
    record=next(p for p in (root/'audit').glob('*.command.json') if json.loads(p.read_bytes())['pid']==process.pid)
    command=json.loads(record.read_bytes());prefix=record.name[:-len('.command.json')]
    tracees=[p for p in (root/'audit').glob(prefix+'.*') if p.suffix[1:].isdigit()]
    target_traces=[p for p in tracees if 'execve(' in p.read_text(errors='replace')]
    assert target_traces,(name,'target never executed')
    if name=='normal':
        value=json.loads(out)
        assert value['ppid']==process.pid and value['session']==os.getsid(0)
        assert value['nice']==19 and value['io_priority']=='idle'
        assert value['args']==['literal space','literal-argument'] and err==b'fixture-stderr-marker\n'
        trace=root/'audit'/(prefix+'.'+str(value['pid']))
        assert trace.read_text(errors='replace').count('execve(')>=2
    elif name=='nonzero':
        assert out==b'exit17-out\n' and err==b'exit17-err\n'
    else:assert out==b'' and err==b'' and command['rc']==-signal.SIGALRM
    results.append(dict(case=name,expected_exit=expected,actual_exit=process.returncode,
                        seconds=time.monotonic()-start,audit_record=str(record),
                        stdout=out.decode(),stderr=err.decode(),
                        intentional_signal_test=name=='target_sigalrm'))

# Exercise the exact startup-ignore function with a real alarm expiring during a
# four-second pre-exec delay; then use the exact traced bootstrap to restore it.
tree=ast.parse(wrapper.read_bytes())
function=next(node for node in tree.body if isinstance(node,ast.FunctionDef) and node.name=='ignore_startup_alarm')
bootstrap=next(ast.literal_eval(node.value) for node in tree.body if isinstance(node,ast.Assign) and any(isinstance(t,ast.Name) and t.id=='bootstrap' for t in node.targets))
namespace=dict(signal=signal)
exec(compile(ast.Module(body=[function],type_ignores=[]),str(wrapper),'exec'),namespace)
def delayed_startup():
    namespace['ignore_startup_alarm']()
    signal.alarm(3)
    time.sleep(4)
    assert signal.alarm(0)==0
prefix=root/'audit'/('startup_alarm_probe_'+uuid.uuid4().hex)
env=dict(os.environ,OPENBLAS_NUM_THREADS='1',OMP_NUM_THREADS='1',MKL_NUM_THREADS='1',TMPDIR=str(root/'tmp'),XDG_CACHE_HOME=str(root/'cache'))
start=time.monotonic()
process=subprocess.run(['strace','-DDD','-ff','-yy','-s','4096','-e','trace=%file','-o',str(prefix),
                        python,'-B','-c',bootstrap,python,'-B','-c',
                        "import signal;assert signal.getsignal(signal.SIGALRM)==signal.SIG_DFL;assert signal.alarm(0)==0;print('startup-alarm-expired-and-target-restored')"],
                       preexec_fn=delayed_startup,capture_output=True,timeout=45,env=env)
duration=time.monotonic()-start
assert process.returncode==0 and process.stdout==b'startup-alarm-expired-and-target-restored\n' and not process.stderr
assert duration>=4
results.append(dict(case='real_startup_alarm_expiry',actual_exit=0,seconds=duration,alarm_seconds=3,pre_exec_wait_seconds=4,
                    exact_fixture_function=True,exact_fixture_bootstrap=True,trace_prefix=str(prefix)))
print(json.dumps(dict(wrapper=str(wrapper),wrapper_sha256=hashlib.sha256(wrapper.read_bytes()).hexdigest(),
                     candidate_roles_invoked=0,remote_worker_signals=0,cases=results)))
