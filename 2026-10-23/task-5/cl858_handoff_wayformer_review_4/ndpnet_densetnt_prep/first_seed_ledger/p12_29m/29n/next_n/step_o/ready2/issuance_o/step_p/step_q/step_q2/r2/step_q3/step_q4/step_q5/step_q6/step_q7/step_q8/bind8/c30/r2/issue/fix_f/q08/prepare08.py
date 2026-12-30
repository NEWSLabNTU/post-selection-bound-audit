"""PC custodian. Run only under the existing private lock. Never emits an approval.
Inputs are separately authenticated dispatch instructions, not a serialized live
control, member, admin buffer, signature key, witness or observation.
The original authorizer must specifically clear these inputs for the wrapper log."""
import sys,json,time,re,types,base64
from pathlib import Path
from hashlib import sha256
HERE=Path(__file__).resolve().parent
D=HERE.parents[5]
T=D.parents[18]
ROOT=T/'cl_mainline_coord_resume_20261226/takeover'
JOIN='3dde5f030b952a6d1bd2216821322aae71d1e4a22f8408722b3b50bb42d28e8d'
WRAP='a921bbcccfaa8e6647291d72f8651666ff7786c9a075389d73f832d0a3abe3a2'
PREFIX=['NDP_CONTROL_ONCE','P12_ND_29Q08','P12_ND_29Q_AUDIT08','1','241','172800']
HOST='10.4.42.241'
SECTIONS={'holder':{'index','epoch','listed','CP','pair'},
          'review':{'approved_fields','issuer_pin','trust','grant_cap','unit','rows','extra'},
          'desk':{'grant_bytes','terms','quote','valid_from_ns','valid_until_ns','observer','paths',
                  'floor_bytes','floor_nodes'}}
HEAD="""nvidia-smi --help >/dev/null 2>&1 || exit $?
set -eu
umask 077
ulimit -c 0
/usr/bin/env -i PATH=/usr/bin:/bin HOME=/home/thsxw LANG=C.UTF-8 CUDA_VISIBLE_DEVICES='' NVIDIA_VISIBLE_DEVICES=void CUDA_CACHE_DISABLE=1 XDG_CACHE_HOME=/dev/null OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 NUMEXPR_NUM_THREADS=1 BLIS_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1 /usr/bin/taskset -c 23 /mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python -IB -X utf8 - <<'ND_FOREGROUND_07' &
"""
def need(v):
    if not v:raise ValueError('hold')
def h(b):return sha256(b).hexdigest()
def unique(items):
    d=dict(items)
    need(len(items)==len(d))
    return d
def parse(b):return json.loads(b,object_pairs_hook=unique)
def get(p,pin=None):
    need(p.resolve(strict=True)==p and p.is_file() and p.stat().st_nlink==1)
    raw=p.read_bytes()
    need(pin is None or h(raw)==pin)
    return raw
def decode(blobs):
    need(set(blobs)==set(SECTIONS))
    fields={}
    for k,v in SECTIONS.items():
        part=parse(blobs[k])
        need(type(part) is dict and set(part)==v and not set(part)&set(fields))
        fields.update(part)
    return fields
def index(i):
    need(i==dict(cell='NDPNet',purpose='control-supervise',attempt=PREFIX[1],domain=PREFIX[2],sequence=1)
         and type(i['sequence']) is int)
def header(fields):
    index(fields['index'])
    need(type(fields['epoch']) is str and fields['epoch'] and fields['listed']['epoch']==fields['epoch'])
    return fields
def bridge():
    p=HERE/'join08.py'
    m=types.ModuleType('nd_custody')
    m.__file__=str(p)
    exec(compile(get(p,JOIN),str(p),'exec',dont_inherit=True),vars(m))
    return m
def pair(md,ack):
    lines=ack.decode('utf-8-sig').splitlines()
    need(lines[0].startswith('commit_gate v6 on ') and lines[-1]=='RESULT: PASS'
         and lines[1]=='draft sha256 after fill: '+h(md))
