"""Local builder. No connection, deployment or execution."""
import hashlib
from pathlib import Path, PurePosixPath
import re,sys

HERE=Path(__file__).resolve().parent
ROOT=PurePosixPath('/home/thsxw/cl436_womd_reader/p12_29j')
HEAD="""nvidia-smi --help >/dev/null 2>&1 || exit $?
set -eu
umask 077
ulimit -c 0
export CUDA_VISIBLE_DEVICES='' NVIDIA_VISIBLE_DEVICES=void CUDA_CACHE_DISABLE=1 XDG_CACHE_HOME=/dev/null
exec /mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python -IBS - <<'AB_METER_PC'
"""
def sha(raw): return hashlib.sha256(raw).hexdigest()

def compile_pair(cmd,exe,rel,attempt):
    path=PurePosixPath(cmd)
    if (not path.is_relative_to(ROOT) or str(path)!=cmd or '..' in path.parts
        or not re.fullmatch(r'/[a-zA-Z0-9_./-]+\.sh',cmd)
        or not re.fullmatch('[a-zA-Z0-9][a-zA-Z0-9_-]{0,31}',attempt)
        or any(not re.fullmatch('[a-f0-9]{64}',v) for v in (exe,rel))):
        raise ValueError('scope')
    mod=(HERE/'meter.in').read_text(encoding='ascii').replace('__ORDER__',repr((cmd,exe,rel,attempt)))
    watch=(mod+'\nraise SystemExit(main("watch"))\n').encode('ascii')
    start=mod+'\nraise SystemExit(main("start",'+repr(watch)+'))\n'
    poll=mod[:mod.index('def save(')]+mod[mod.index('def get('):mod.index('def verify():')]+"""
try:
 need(os.getuid()==os.geteuid()!=0 and os.uname().nodename.split('.')[0]=='newslab-server-241')
 checked(ROOT,True)
 data=status()
except Exception:
 data=dict(state='ADMIN_HOLD')
print(dumps(dict(data,attempt=ID,bind=PIN)).decode('ascii'),flush=True)
raise SystemExit(int(data['state'] not in ('RUNNING','COMPLETE','SUBMITTED')))
"""
    for code in (watch,start,poll):
        compile(code,'meter','exec')
    return {name:(HEAD+code+'AB_METER_PC\n').encode('ascii')
            for name,code in [('start.sh',start),('status.sh',poll)]}
if __name__=='__main__':
    items=compile_pair(*sys.argv[1:])
    out=HERE/sys.argv[4]
    out.mkdir()
    for name,raw in items.items():
        dest=out/name
        with dest.open('xb') as f: f.write(raw)
        if dest.read_bytes()!=raw: raise ValueError('readback')
        print(name,len(raw),sha(raw))
