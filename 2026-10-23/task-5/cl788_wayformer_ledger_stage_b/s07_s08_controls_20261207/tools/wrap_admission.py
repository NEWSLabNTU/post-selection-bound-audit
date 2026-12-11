"""Row A1 of ACCEPTANCE_PLAN_S07_S08_CONTROLS_r1.md.

  wrap_admission.py read <admission_out>
      writes admission_read_142.sh: read-only; prints the reading and A1_VERDICT OK (exit 0) or A1_VERDICT WAIT (exit 4).
  wrap_admission.py launch <admission_script> <launch_script> <out>
      writes <out> = the admission script's exact bytes, then the launch script's exact bytes in a quoted here-document
      run by `exec bash -s`. With `set -eu`, a WAIT verdict ends the call before the launch is reached.

Admitted only if: the 08 GPU chain's exit.txt reads 0 and failed_phase.txt is absent; no process of thsxw has '/cl807/'
in its arguments; no compute process is on the MIG's parent GPU (the MIG is 7g.40gb, the whole GPU); NVML MIG free
>= 30064771072; /tmp3 has >= 1 TB available.
"""
from pathlib import Path
from hashlib import sha256
import sys

ADMISSION = r'''#!/usr/bin/env bash
set -eu
# A1 admission read (CL807 supplement 01, plan row A1). Read-only.
t=/tmp3/thsxw_wf/cl807/s08_gates_r1/launch/gpu_chain_01
echo "=== date $(date -Iseconds)"
for f in pid.txt exit.txt failed_phase.txt zero_exit.txt rehearsal_exit.txt access_exit.txt; do printf '=== %s: %s\n' "$f" "$(cat "$t/$f" 2>/dev/null || echo absent)"; done
nvidia-smi -L
/usr/bin/python3 -I -S -B - <<'CL807_SUPP01_A1'
from pathlib import Path
from datetime import datetime
import ctypes, json, os, subprocess, sys
MIG = 'MIG-1f985427-c4d5-5325-8248-9d6294931ce8'; PARENT = 'GPU-d675772b-2b14-5155-8855-14786b425f58'; MINIMUM = 30064771072
t = Path('/tmp3/thsxw_wf/cl807/s08_gates_r1/launch/gpu_chain_01')
lib = ctypes.CDLL('libnvidia-ml.so.1')
def call(n, a, ty):
    f = getattr(lib, n); f.argtypes = ty; f.restype = ctypes.c_int; r = f(*a)
    if r: raise RuntimeError((n, r))
class M(ctypes.Structure): _fields_ = [('total', ctypes.c_ulonglong), ('free', ctypes.c_ulonglong), ('used', ctypes.c_ulonglong)]
call('nvmlInit_v2', [], [])
try:
    h = ctypes.c_void_p(); call('nvmlDeviceGetHandleByUUID', [MIG.encode(), ctypes.byref(h)], [ctypes.c_char_p, ctypes.POINTER(ctypes.c_void_p)])
    m = M(); call('nvmlDeviceGetMemoryInfo', [h, ctypes.byref(m)], [ctypes.c_void_p, ctypes.POINTER(M)])
finally:
    call('nvmlShutdown', [], [])
apps = subprocess.run(['nvidia-smi', '--query-compute-apps=gpu_uuid,pid,used_memory', '--format=csv,noheader,nounits'],
                      capture_output=True, text=True, check=True).stdout.splitlines()
on_mig = [a for a in apps if a.split(',')[0].strip() == PARENT]
procs = subprocess.run(['ps', '-u', 'thsxw', '-o', 'pid=,etimes=,args='], capture_output=True, text=True, check=True).stdout.splitlines()
cl807 = [p.strip()[:240] for p in procs if '/cl807/' in p]
exitv = (t / 'exit.txt').read_text().strip() if (t / 'exit.txt').is_file() else None
st = os.statvfs('/tmp3'); avail = st.f_bavail * st.f_frsize
reasons = []
if exitv != '0': reasons.append('08 GPU chain exit.txt is %r, not 0' % exitv)
if (t / 'failed_phase.txt').is_file(): reasons.append('08 GPU chain failed_phase.txt present')
if cl807: reasons.append('CL807 process present')
if on_mig: reasons.append('compute process on the MIG parent GPU')
if m.free < MINIMUM: reasons.append('MIG free %d below %d' % (m.free, MINIMUM))
if avail < 10**12: reasons.append('/tmp3 available below 1 TB')
row = dict(at=datetime.now().astimezone().isoformat(timespec='seconds'), mig=MIG, mig_total=m.total, mig_free=m.free, mig_used=m.used,
           minimum_free_bytes=MINIMUM, compute_apps=apps, cl807_processes=cl807, chain_exit=exitv, tmp3_available=avail, reasons=reasons)
print('A1_ADMISSION', json.dumps(row, sort_keys=True), flush=True)
print('A1_VERDICT', 'OK' if not reasons else 'WAIT', flush=True)
sys.exit(0 if not reasons else 4)
CL807_SUPP01_A1
'''
END = 'CL807_SUPP01_LAUNCH_EOF'

def write_new(path, text):
    with Path(path).open('x', encoding='utf-8', newline='\n') as f:
        f.write(text)
    return sha256(Path(path).read_bytes()).hexdigest()

if sys.argv[1] == 'read' and len(sys.argv) == 3:
    print('ADMISSION_WRITTEN', sys.argv[2], write_new(sys.argv[2], ADMISSION))
elif sys.argv[1] == 'launch' and len(sys.argv) == 5:
    adm, src = Path(sys.argv[2]).read_bytes(), Path(sys.argv[3]).read_bytes()
    if adm != ADMISSION.encode('utf-8'):
        raise ValueError('admission script bytes differ from this tool\'s admission text')
    body = src.decode('utf-8')
    if END in body or 'CL807_SUPP01_A1' in body or not body.endswith('\n') or not body.startswith('#!/usr/bin/env bash\n'):
        raise ValueError('launch script: delimiter present, no final newline, or no bash shebang')
    tail = ('# A1 admitted: launch %s sha256 %s (bytes unchanged below)\n' % (Path(sys.argv[3]).name, sha256(src).hexdigest())
            + "exec bash -s <<'" + END + "'\n" + body + END + '\n')
    print('GATED_LAUNCH_WRITTEN', sys.argv[4], write_new(sys.argv[4], ADMISSION + tail),
          'admission', sha256(adm).hexdigest(), 'launch', sha256(src).hexdigest())
else:
    raise SystemExit(__doc__)
