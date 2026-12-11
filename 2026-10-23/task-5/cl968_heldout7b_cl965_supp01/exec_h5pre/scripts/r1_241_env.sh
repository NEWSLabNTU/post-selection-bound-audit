#!/bin/bash
# CL968 H5 host precheck, round 1 on 241 (read-only). Dispatch 6f94ee19 section 1 item 4.
# Reads only /home/thsxw/cl133 and runs the CL133 interpreter for version prints (-I -B, no writes).
# Does not run the writer. Does not touch the dev H5 or any label table.
# Timeouts: hashing 1,473 files / 93.5 MB (CL133 REPORT section 6) takes seconds; 300 s is a wide margin.
set -u
export LC_ALL=C
B=/home/thsxw/cl133
PY=/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python
fh() { awk '{ l=tolower($0); if (l ~ /split|confirm|heldout|sealed|truth|judgement/ || $0 ~ /留出|封存|真值/) n++; else print } END { print "   [hidden by name filter: " n+0 "]" }'; }

echo "== host / clock"; hostname; date '+%F %T %z'
echo "== nvidia-smi"; nvidia-smi
echo "== free -g"; free -g
echo "== df -h /home"; timeout 60 df -h /home; echo "[df rc $?]"
echo "== cpu"; lscpu | grep -E '^(Architecture|Model name|CPU\(s\)|Thread\(s\) per core|Core\(s\) per socket|Socket\(s\))'
echo "== avx512 flags in /proc/cpuinfo (first cpu)"; grep -m1 '^flags' /proc/cpuinfo | tr ' ' '\n' | grep '^avx512' | sort | tr '\n' ' '; echo "[end flags]"
echo "== os"; grep -E '^(PRETTY_NAME|VERSION_ID)=' /etc/os-release; uname -sr

echo "== ls $B"; timeout 30 ls -la --time-style=+%F_%T $B 2>&1 | fh
for d in E code inputs src; do echo "-- ls $B/$d"; timeout 30 ls -la --time-style=+%F_%T $B/$d 2>&1 | fh; done

echo "== E package sha256"; (cd $B/E && timeout 60 sha256sum *.py)
echo "== code dir sha256"; (cd $B/code && timeout 60 sha256sum *)
echo "== inputs + plan sha256"; (cd $B && timeout 60 sha256sum inputs/* plan_cl133_b1.json)
echo "== src: file counts"
(cd $B/src && echo "all files: $(timeout 120 find . -type f | wc -l)"; echo "files under __pycache__: $(timeout 120 find . -type f -path '*/__pycache__/*' | wc -l)")
echo "== src sha256 (excluding __pycache__, sorted, format of CL133 evidence/step2/src_sha256.txt)"
(cd $B/src && timeout 300 nice -n 19 find . -type f ! -path '*/__pycache__/*' -print0 | sort -z | xargs -0 sha256sum)
echo "[src sha rc $?]"

echo "== CL133 interpreter versions"
nice -n 19 "$PY" -I -B - <<'PYEOF'
import sys, numpy, h5py
print('python', sys.version.replace('\n', ' '))
print('executable', sys.executable)
print('numpy', numpy.__version__, numpy.__file__)
print('h5py', h5py.__version__)
try:
    from numpy._core._multiarray_umath import __cpu_features__ as F
    print('numpy cpu features AVX512 true:', sorted(k for k, v in F.items() if v and k.startswith('AVX512')))
    print('numpy cpu features AVX2:', F.get('AVX2'))
except Exception as e:
    print('numpy cpu features: n/a', repr(e))
PYEOF
echo "[env python rc $?]"
echo "== end $(date '+%F %T %z')"
