"""Disposable audit launcher; file-backed capture prevents a tracer retaining SSH pipes."""
from pathlib import Path
import json,os,subprocess,sys,uuid
ROOT=Path('/home/thsxw/cl131/cl286_rehearsal241_02')
prefix=ROOT/'audit'/('ssh_'+uuid.uuid4().hex)
assert ROOT.resolve()==ROOT and (ROOT/'audit').resolve()==ROOT/'audit'
env=dict(os.environ,OPENBLAS_NUM_THREADS='1',OMP_NUM_THREADS='1',MKL_NUM_THREADS='1',
         TMPDIR=str(ROOT/'tmp'),XDG_CACHE_HOME=str(ROOT/'cache'),
         TORCH_HOME=str(ROOT/'cache/torch'),MPLCONFIGDIR=str(ROOT/'cache/matplotlib'))
argv=['strace','-DDD','-ff','-yy','-s','4096','-e','trace=%file','-o',str(prefix)]+sys.argv[1:]
with prefix.with_suffix('.stdout').open('xb') as out,prefix.with_suffix('.stderr').open('xb') as err:
    process=subprocess.run(argv,stdout=out,stderr=err,env=env)
prefix.with_suffix('.command.json').write_text(json.dumps(dict(argv=argv,rc=process.returncode,pid=os.getpid()))+'\n')
sys.stdout.buffer.write(prefix.with_suffix('.stdout').read_bytes())
sys.stderr.buffer.write(prefix.with_suffix('.stderr').read_bytes())
raise SystemExit(process.returncode)
