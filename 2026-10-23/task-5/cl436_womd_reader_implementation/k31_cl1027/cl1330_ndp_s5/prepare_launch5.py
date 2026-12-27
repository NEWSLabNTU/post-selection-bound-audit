"""Serialize an independently released grant and a single, nonretrying launch request."""
from pathlib import Path
from hashlib import sha256
import sys
import host5 as h
D=Path(__file__).resolve().parent
manifest=sha256((D/"code/FILES.json").read_bytes()).hexdigest()
grant=Path(sys.argv[1]).read_bytes()
token=sys.argv[2]
assert grant==h.pack(h.grant_for(manifest)) and sha256(grant).hexdigest()==token
d=h.ROOT
body=f"""set -euo pipefail
umask 077
test "$(hostname)" = newslab-server-241
test "$(id -u)" = 1000090
cd {d}
test "$(pwd -P)" = {d}
test ! -e cal.1.P0.0.0.used
test ! -L cal.1.P0.0.0.used
test ! -e grant.json
test ! -e timing.jsonl
test ! -e exit.rc
test "$(sha256sum code/FILES.json | cut -d' ' -f1)" = {manifest}
test "$(sha256sum code/host5.py | cut -d' ' -f1)" = {sha256((D/'code/host5.py').read_bytes()).hexdigest()}
test "$(sha256sum {h.PY} | cut -d' ' -f1)" = 181f1035a41fb4dcfe6b56fd0fc7bbe3bd80eb361b55a1d54ad44bcb36c508c8
set -C
cat >grant.json <<'GRANT'
{grant.decode().rstrip()}
GRANT
chmod 400 grant.json
test "$(sha256sum grant.json | cut -d' ' -f1)" = {token}
export CUDA_VISIBLE_DEVICES='' MKL_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 NUMEXPR_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1
nohup setsid bash --noprofile --norc -c '
set -Cu
nice -n 19 ionice -c3 taskset -c 23 {h.PY} -IB -u code/host5.py one {token} </dev/null >timing.jsonl
rc=$?
echo "$rc" >exit.rc
exit "$rc"
' </dev/null >/dev/null 2>&1 &
echo controller_pid "$!"
sleep 8
test ! -e cal.1.P0.0.0.used || cat cal.1.P0.0.0.used
test ! -f timing.jsonl || cat timing.jsonl
test ! -f exit.rc || cat exit.rc
"""
with (D/"start_one.sh").open("xb") as f:f.write(body.encode())
print("request",sha256(body.encode()).hexdigest())
