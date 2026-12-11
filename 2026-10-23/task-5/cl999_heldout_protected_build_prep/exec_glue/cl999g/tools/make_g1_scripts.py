"""CL999G supplement 01: build launch/g1_02_selftest_241.sh (deploy code_g1 by base64 tar, run the synthetic
self-test under strace, check the trace).  Prints file names and digests only.
usage: python -I -B make_g1_scripts.py G_DIR      (G_DIR = exec_glue/cl999g)
"""
import base64
import hashlib
import io
import sys
import tarfile
from pathlib import Path

G = Path(sys.argv[1])
CODE = G / 'code'
FILES = ('ho7b_join_reader.py', 'restage_v0L.py', 'dev_control_compare.py', 'classify_restage_01.py',
         'selftest_g1.py', 'selftest_trace_check.py')
J = '/home/thsxw/cl999_glue_rehearsal/join_build'
W = '/home/thsxw/cl999_ho7b_decision'
PY = '/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python'
PAD = 4 * 1024 ** 3


def tar_bytes():
    buf = io.BytesIO()
    with tarfile.open(fileobj=buf, mode='w', format=tarfile.USTAR_FORMAT) as tar:
        for name in FILES:
            data = (CODE / name).read_bytes()
            info = tarfile.TarInfo(name)
            info.size, info.mode, info.mtime, info.uid, info.gid = len(data), 0o600, 0, 0, 0
            info.uname = info.gname = ''
            tar.addfile(info, io.BytesIO(data))
    return buf.getvalue()


sums = ''.join('%s  %s\n' % (hashlib.sha256((CODE / n).read_bytes()).hexdigest(), n) for n in FILES)
payload = base64.encodebytes(tar_bytes()).decode('ascii')
script = f'''set -u
umask 077
# CL999G supplement 01, g1_02: deploy code_g1 into the rehearsal root, run the synthetic self-test under strace, check
# the trace.  Synthetic inputs only (st01); reads W/code_r3 as code only; never a real H5, cache, label or seal package.
echo "241 clock: $(date '+%F %T %z')"
nvidia-smi --query-gpu=index,memory.used,utilization.gpu --format=csv
free -g | head -2
df -Pk /home | tail -1
J={J}
C="$J/code_g1"
T="$J/st01"
W={W}
PY={PY}
avail=$(df -Pk /home | tail -1 | awk '{{print $4}}')
if test "$avail" -lt 104857600; then echo "df: under the 100 GiB margin, stop"; exit 4; fi
if test -e "$C" || test -e "$T"; then echo "code_g1 or st01 already exists, stop"; exit 4; fi
mkdir -p -m 0700 "$J"
mkdir -m 0700 "$C"
base64 -d > "$J/code_g1.tar" <<'B64'
{payload}B64
tar -C "$C" -xf "$J/code_g1.tar"
if ( cd "$C" && sha256sum -c --quiet <<'SUMS'
{sums}SUMS
); then echo "code_g1 {len(FILES)} files MATCH"; else echo "code_g1 MISMATCH, stop"; exit 4; fi
echo "== bound code read by the test (W/code_r3, code only)"
( cd "$W/code_r3" && sha256sum apply_heldout_r3.py prejoin.py cl131/common.py cl131/cache_build.py cl131/scoring.py )
command -v strace >/dev/null || {{ echo "strace missing, stop"; exit 4; }}
echo "selftest start (241 clock): $(date '+%F %T %z')"
strace -f -qq -yy -e trace=open,openat,openat2 -o "$J/st01.trace" nice -n 19 "$PY" -I -B "$C/selftest_g1.py" "$W/code_r3" "$C" "$T" {PAD} </dev/null > "$J/st01.out" 2>&1
echo "selftest rc $?"
echo "selftest end (241 clock): $(date '+%F %T %z')"
"$PY" -I -B "$C/selftest_trace_check.py" "$J/st01.trace" "$T" "$C" </dev/null > "$J/st01_trace.out" 2>&1
echo "trace check rc $?"
echo "== st01.out"
cat "$J/st01.out"
echo "== st01_trace.out"
cat "$J/st01_trace.out"
echo "== digests"
sha256sum "$J/st01.out" "$J/st01_trace.out" "$J/st01.trace" "$J/code_g1.tar"
du -sk "$T"
df -Pk /home | tail -1
echo "== end $(date '+%F %T %z')"
'''
out = G / 'launch' / 'g1_02_selftest_241.sh'
with open(out, 'x', newline='\n', encoding='ascii') as handle:
    handle.write(script)
print('wrote', out.name, hashlib.sha256(out.read_bytes()).hexdigest())
print(sums, end='')
