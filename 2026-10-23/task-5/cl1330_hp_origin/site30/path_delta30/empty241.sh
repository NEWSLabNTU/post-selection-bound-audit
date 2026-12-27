set -eu
umask 077
export LC_ALL=C PATH=/usr/bin:/bin
test "$(hostname)" = newslab-server-241
test "$(id -u)" = 1000090
cd /tmp
PY=/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python
test "$(sha256sum "$PY" | cut -c1-64)" = 181f1035a41fb4dcfe6b56fd0fc7bbe3bd80eb361b55a1d54ad44bcb36c508c8
env -i HOME=/tmp PATH=/usr/bin:/bin LANG=C.UTF-8 CUDA_VISIBLE_DEVICES= "$PY" -IBS - <<'PATH_ONLY'
"""Two short-lived interpreter selection probes only. Temporary marker is never imported."""
import json,os,subprocess,sys,tempfile
from pathlib import Path
assert sys.flags.isolated and sys.dont_write_bytecode and sys.flags.no_site
assert sys.version_info[:2]==(3,10)
site_root=Path('/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128')
base=Path(sys.executable)
assert base.is_absolute() and sys.prefix==sys.base_prefix
def require(cond):
    if not cond:raise RuntimeError('ambiguous probe')
code="""import sys,os,json,importlib.util
from pathlib import Path
print(json.dumps(dict(executable=sys.executable,prefix=sys.prefix,base=sys.base_prefix,
binary=os.readlink('/proc/self/exe'),isolated=sys.flags.isolated,no_bytecode=sys.dont_write_bytecode,
marker=importlib.util.find_spec('q6_path_only_bf8c53e2') is not None,
argv0=Path('/proc/self/cmdline').read_bytes().split(b'\\0')[0].decode(),
path=os.environ['PATH'],version=sys.version.split()[0])))
"""
with tempfile.TemporaryDirectory(prefix='q6_interp_',dir='/tmp') as tmp:
    t=Path(tmp)
    v=t/'reader_env'
    if base==site_root/'bin/python':
        env=site_root
        mode='241-original'
    else:
        require(str(base)=='/usr/bin/python3')
        mode='local-mirror'
        env=t/site_root.relative_to('/')
        (env/'bin').mkdir(parents=True)
        (env/'bin/python').symlink_to(base)
    (v/'bin').mkdir(parents=True)
    (v/'bin/python').symlink_to(env/'bin/python')
    (v/'pyvenv.cfg').write_text('home = '+str(env/'bin')+'\ninclude-system-site-packages = true\n')
    pkg=v/'lib/python3.10/site-packages/q6_path_only_bf8c53e2'
    pkg.mkdir(parents=True)
    (pkg/'__init__.py').touch(exist_ok=False)
    cwd=t/'empty'
    cwd.mkdir()
    print(mode,sys.version.split()[0],flush=True)
    for key,pre in [('installed',''),('reader_first',str(v/'bin')+':')]:
        e=dict(PATH=pre+str(env/'bin')+':/usr/bin:/bin',HOME=tmp,LANG='C.UTF-8',
               OMP_NUM_THREADS='4',MKL_NUM_THREADS='4',OPENBLAS_NUM_THREADS='4',CUDA_VISIBLE_DEVICES='',
               PYTHONHASHSEED='0',PYTHONDONTWRITEBYTECODE='1',PYTHONNOUSERSITE='1',
               TMPDIR=tmp,XDG_CACHE_HOME=tmp,MPLCONFIGDIR=tmp)
        p=subprocess.run(['python','-I','-B','-c',code],executable=str(v/'bin/python'),env=e,cwd=cwd,
                         stdin=subprocess.DEVNULL,stdout=subprocess.PIPE,stderr=subprocess.PIPE,timeout=12)
        print(key,'exit',p.returncode,'stderr_bytes',len(p.stderr),flush=True)
        require(p.returncode==0 and not p.stderr)
        row=json.loads(p.stdout)
        print(json.dumps(row,sort_keys=True),flush=True)
        require(row['argv0']=='python' and row['isolated']==1 and row['no_bytecode'] and row['path']==e['PATH'])
        require(Path(row['binary']).samefile(base))
        require(row['marker']==(Path(row['prefix'])==v))
        if key=='reader_first':require(row['marker'] and Path(row['executable'])==v/'bin/python')
PATH_ONLY
