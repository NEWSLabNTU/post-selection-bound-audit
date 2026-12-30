nvidia-smi -i 1 --query-gpu=index --format=csv,noheader,nounits || exit $?
set -eu
umask 077
exec /home/thsxw/cl820/cl823/venv/bin/python -IB -X utf8 - <<'END_SURVEY_08'
"""No input or model. Use the original one-card binding, no process listing."""
import sys, os, subprocess, shutil, time, socket, json
from pathlib import Path
from importlib import metadata
PY='/home/thsxw/cl820/cl823/venv/bin/python'
GPU='GPU-911e7491-9515-5b40-860a-2a3e24c60be8'
E=Path('/home/thsxw/mtr_eval_118_20261212')
P=E/'prod_r1'
N=Path('/home/thsxw/labdrive_home/mtr_formal/nuplan')
def need(ok,why):
    if not ok: raise ValueError(why)
def emit(tag,**fields):
    print(tag,json.dumps(dict(when=time.time(),**fields),sort_keys=True,allow_nan=False),flush=True)
def survey(use_card=True):
    host=socket.gethostname()
    need(host=='newslab-118-server' and sys.executable==PY,'identity')
    devices=[os.stat(p).st_dev for p in (P,N)]
    space=[shutil.disk_usage(p).free for p in (P,N)]
    ram=int(next(x for x in Path('/proc/meminfo').read_text().splitlines() if x.startswith('MemAvailable:')).split()[1])*1024
    versions={k:metadata.version(k) for k in ('torch','numpy')}
    free=None
    if use_card:
        line=subprocess.check_output(['nvidia-smi','-i',GPU,'--query-gpu=index,uuid,name,memory.free','--format=csv,noheader,nounits'],text=True,timeout=30).strip()
        fields=[x.strip() for x in line.split(',')]
        need(len(fields)==4 and fields[:3]==['1',GPU,'NVIDIA GeForce RTX 4090'] and fields[3].isdecimal(),'GPU1')
        free=int(fields[3])
    emit('RESOURCES',host=host,python=sys.version.split()[0],packages=versions,devices=devices,free_B=space,host_B=ram,gpu1_mib=free)
    return free,ram,space
survey()
END_SURVEY_08
