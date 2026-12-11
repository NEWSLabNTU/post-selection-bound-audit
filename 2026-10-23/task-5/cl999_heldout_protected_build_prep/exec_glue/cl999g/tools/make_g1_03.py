"""CL999G supplement 01: build launch/g1_03_tracecheck02_241.sh (deploy selftest_trace_check_02.py to join_build/tools_g1
and run it on the saved st01.trace; no test is re-run).  Prints the script name and digests.
usage: python -I -B make_g1_03.py G_DIR
"""
import base64
import hashlib
import sys
from pathlib import Path

G = Path(sys.argv[1])
name = 'selftest_trace_check_02.py'
data = (G / 'code' / name).read_bytes()
sha = hashlib.sha256(data).hexdigest()
payload = base64.encodebytes(data).decode('ascii')
script = f'''set -u
umask 077
# CL999G supplement 01, g1_03: run the trace checker v02 on the saved st01.trace (record #6502); no test re-run.
echo "241 clock: $(date '+%F %T %z')"
df -Pk /home | tail -1
J=/home/thsxw/cl999_glue_rehearsal/join_build
D="$J/tools_g1"
PY=/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python
if test -e "$D"; then echo "tools_g1 exists, stop"; exit 4; fi
mkdir -m 0700 "$D"
base64 -d > "$D/{name}" <<'B64'
{payload}B64
test "$(sha256sum -- "$D/{name}" | cut -d" " -f1)" = {sha} || {{ echo "checker MISMATCH, stop"; exit 4; }}
echo "checker {sha[:8]} MATCH"
sha256sum -- "$J/st01.trace" "$J/code_g1/classify_restage_01.py"
"$PY" -I -B "$D/{name}" "$J/st01.trace" "$J/st01" "$J/code_g1" </dev/null > "$J/st01_trace_02.out" 2>&1
echo "trace check 02 rc $?"
cat "$J/st01_trace_02.out"
sha256sum -- "$J/st01_trace_02.out"
echo "== end $(date '+%F %T %z')"
'''
out = G / 'launch' / 'g1_03_tracecheck02_241.sh'
with open(out, 'x', newline='\n', encoding='ascii') as handle:
    handle.write(script)
print('wrote', out.name, hashlib.sha256(out.read_bytes()).hexdigest(), 'checker', sha)
