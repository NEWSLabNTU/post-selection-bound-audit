"""Disposable audit launcher; file-backed capture prevents a tracer retaining SSH pipes."""
from pathlib import Path
import json,os,signal,subprocess,sys,uuid
ROOT=Path('/home/thsxw/cl131/cl286_rehearsal241_03')
prefix=ROOT/'audit'/('ssh_'+uuid.uuid4().hex)
assert ROOT.resolve()==ROOT and (ROOT/'audit').resolve()==ROOT/'audit'
env=dict(os.environ,OPENBLAS_NUM_THREADS='1',OMP_NUM_THREADS='1',MKL_NUM_THREADS='1',
         TMPDIR=str(ROOT/'tmp'),XDG_CACHE_HOME=str(ROOT/'cache'),
         TORCH_HOME=str(ROOT/'cache/torch'),MPLCONFIGDIR=str(ROOT/'cache/matplotlib'))
# strace 5.16's -D tracee sets alarm(3) before waiting for its tracer, then
# cancels it before execve. Idle-I/O startup can outlast that guard. Ignore
# SIGALRM only in that startup process; the traced bootstrap restores the
# original target's default disposition before exec, retaining its PID/session.
if signal.getsignal(signal.SIGALRM)!=signal.SIG_DFL:
    raise RuntimeError('audit launcher requires the inherited default SIGALRM disposition')
def ignore_startup_alarm():
    signal.signal(signal.SIGALRM,signal.SIG_IGN)
bootstrap="""import os,signal,sys
assert signal.alarm(0)==0, 'strace startup timer was not cancelled'
for name in ('SIGALRM','SIGPIPE','SIGXFZ','SIGXFSZ'):
    if hasattr(signal,name):signal.signal(getattr(signal,name),signal.SIG_DFL)
os.execvpe(sys.argv[1],sys.argv[1:],os.environ)
"""
argv=['strace','-DDD','-ff','-yy','-s','4096','-e','trace=%file','-o',str(prefix),
      sys.executable,'-B','-c',bootstrap]+sys.argv[1:]
with prefix.with_suffix('.stdout').open('xb') as out,prefix.with_suffix('.stderr').open('xb') as err:
    process=subprocess.run(argv,stdout=out,stderr=err,env=env,preexec_fn=ignore_startup_alarm)
prefix.with_suffix('.command.json').write_text(json.dumps(dict(argv=argv,rc=process.returncode,pid=os.getpid()))+'\n')
sys.stdout.buffer.write(prefix.with_suffix('.stdout').read_bytes())
sys.stderr.buffer.write(prefix.with_suffix('.stderr').read_bytes())
raise SystemExit(process.returncode)
