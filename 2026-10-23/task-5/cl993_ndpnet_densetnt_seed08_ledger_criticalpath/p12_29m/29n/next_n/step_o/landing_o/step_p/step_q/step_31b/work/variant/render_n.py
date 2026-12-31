"""PC-only, deterministic byte rendering after the original coordinator supplies
its actual single approved envelope. Does not sign, launch or choose a site root.
Materialize separately in the original private custody, never in a public log.
"""
from hashlib import sha256
from pathlib import Path,PurePosixPath
import re
import sys
D=Path(__file__).resolve().parent
ENTRY='baa31c306a43e2386bfb775199eff04149e1d31474bd9a596f7a9c9911452f1a'
d=D/'launch_dense.py'
if d.resolve()!=d or sha256(d.read_bytes()).hexdigest()!=ENTRY:
    raise ValueError('entry')
sys.path.insert(0,str(D))
import launch_dense as e
if Path(e.__file__).resolve()!=d: raise ValueError('module')
REL='cl993_ndpnet_densetnt_seed08_ledger_criticalpath/p12_29m/29n/next_n'
ENV="nvidia-smi --help >/dev/null 2>&1 || exit $?\nset -eu\numask 077\nulimit -c 0\nexport CUDA_VISIBLE_DEVICES='' NVIDIA_VISIBLE_DEVICES=void CUDA_CACHE_DISABLE=1 XDG_CACHE_HOME=/dev/null\nexport OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 NUMEXPR_NUM_THREADS=1 BLIS_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1"
PYTHON='/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python'

def render(root,approval,expected_digest,approved_python_digest,at_ns):
    """approval is canonical original-control bytes. Never derive approval from the PC spec."""
    e.demand(type(root) is str and re.fullmatch(r'/[A-Za-z0-9_./-]+',root) and
             not root.startswith('//') and '..' not in PurePosixPath(root).parts and
             str(PurePosixPath(root))==root and len(PurePosixPath(root).parts)>2,'root')
    e.demand(type(approval) is bytes and e.positive(at_ns),'input')
    c=e.strict(approval)
    e.validate(c,expected_digest,at_ns,ENTRY,approved_python_digest)
    entry=root+'/'+REL+'/launch_dense.py'
    checks=''.join("printf '%s  %s\\n' "+h+" "+p+" | sha256sum -c --status -\n"
                   for p,h in ((PYTHON,approved_python_digest),(entry,ENTRY)))
    return (ENV+'\n'+checks+'exec '+PYTHON+' -IB -X utf8 '+entry+
            ' --supervise '+expected_digest+'\n').encode('ascii')
