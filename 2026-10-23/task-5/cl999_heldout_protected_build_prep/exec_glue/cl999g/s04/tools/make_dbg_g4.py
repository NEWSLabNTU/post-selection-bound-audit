"""CL999G supplement 04: build launch/g4_dbg_<TAG>_241.sh - deploy the current own code into join_build/code_g4_<TAG>
(digest-checked, stops if it exists), syntax + names + selftest, then start in the background one join_entry run of a
stand-in case (default A) of the existing stand-in root join_build/g4_03 (synthetic labels) with private root
join_build/g4_03/dbg/<CASE>_<TAG>; output join_build/g4_03/dbg/<CASE>_<TAG>.out.  Poll with g4_dbgpoll_<TAG>_241.sh.
usage: python -I -B make_dbg_g4.py T5 TAG [CASE]
"""

import base64
import hashlib
import io
import sys
import tarfile
from pathlib import Path

T5, TAG = Path(sys.argv[1]), sys.argv[2]
CASE = sys.argv[3] if len(sys.argv) > 3 else 'A'
G = T5 / 'cl999_heldout_protected_build_prep' / 'exec_glue' / 'cl999g'
S04 = G / 's04'
OWN = ['join_entry.py', 'join_labels.py', 'join_registered.py', 'join_stats.py', 'join_supp.py', 'make_standins_g4.py',
       'rehearse_g4.py', 'wrapper_g4.py', 'handcheck_g4.py', 'selftest_g4.py', 'names_check_g4.py',
       'check_real_bindings.py', 'dbg_g4.py']
FILES = [(n, S04 / 'code' / n) for n in OWN]
FILES += [('ho7b_join_reader.py', G / 'code' / 'ho7b_join_reader.py'),
          ('syntax_check_01.py', G / 'tools' / 'syntax_check_01.py')]
buf = io.BytesIO()
sums = []
with tarfile.open(fileobj=buf, mode='w', format=tarfile.USTAR_FORMAT) as tar:
    for arc, src in FILES:
        data = src.read_bytes()
        info = tarfile.TarInfo(arc)
        info.size, info.mode, info.mtime = len(data), 0o600, 0
        tar.addfile(info, io.BytesIO(data))
        sums.append((hashlib.sha256(data).hexdigest(), arc))
blob = buf.getvalue()
tar_sha = hashlib.sha256(blob).hexdigest()
payload = base64.encodebytes(blob).decode('ascii')
checks = '\n'.join('test "$(sha256sum -- "$C/%s" | cut -d" " -f1)" = %s || { echo "MISMATCH %s"; bad=1; }' % (a, s, a)
                   for s, a in sums)
script = f'''set -u
umask 077
# CL999G supplement 04/05, debug {TAG}: deploy own code to join_build/code_g4_{TAG}; one join_entry run of stand-in case
# {CASE} (existing stand-ins join_build/g4_03, synthetic labels) into join_build/g4_03/dbg/{CASE}_{TAG}.  No real H5.
echo "241 clock: $(date '+%F %T %z')"
nvidia-smi --query-gpu=index,memory.used,utilization.gpu --format=csv
free -g | head -2
df -Pk /home | tail -1
avail=$(df -Pk /home | tail -1 | awk '{{print $4}}')
test "$avail" -gt 104857600 || {{ echo "less than 100 GiB free on /home, stop"; exit 4; }}
J=/home/thsxw/cl999_glue_rehearsal/join_build
W=/home/thsxw/cl999_ho7b_decision
PY=/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python
C=$J/code_g4_{TAG}
D=$J/g4_03/dbg
cd "$J" || exit 4
for t in "$C" "$D/{CASE}_{TAG}" "$D/{CASE}_{TAG}.out"; do
  if test -e "$t"; then echo "target exists: $t, stop"; exit 4; fi
done
mkdir -p "$D"
mkdir "$C"
base64 -d > "$C.tar" <<'B64'
{payload}B64
test "$(sha256sum -- "$C.tar" | cut -d" " -f1)" = {tar_sha} || {{ echo "tar MISMATCH, stop"; exit 4; }}
tar -x -f "$C.tar" -C "$C" --no-same-owner
bad=0
{checks}
test "$bad" = 0 || {{ echo "digest MISMATCH, stop"; exit 4; }}
echo "tar {tar_sha[:8]}: {len(sums)} files MATCH"
"$PY" -I -B "$C/syntax_check_01.py" "$C" </dev/null | tail -1
"$PY" -I -B "$C/names_check_g4.py" "$C" </dev/null | tail -1
"$PY" -I -B "$C/selftest_g4.py" "$C" "$W/code_r3" "$J/bound" "$W/code_g1/inputs" </dev/null | tail -1
set -- $("$PY" -I -B "$C/dbg_g4.py" --cfg "$J/g4_03" {CASE} </dev/null)
echo "config {CASE}: $1 $2"
nohup setsid bash -c "cd '$J' && '$PY' -I -B '$C/join_entry.py' '$1' '$2' '$D/{CASE}_{TAG}' </dev/null; echo \\"join_entry rc \\$? \\$(date '+%F %T %z')\\"" > "$D/{CASE}_{TAG}.out" 2>&1 < /dev/null &
echo "started pid $!"
sleep 3
cat "$D/{CASE}_{TAG}.out"
echo "== end $(date '+%F %T %z')"
'''
out = S04 / 'launch' / ('g4_dbg_%s_241.sh' % TAG)
with open(out, 'x', newline='\n', encoding='ascii') as handle:
    handle.write(script)
poll = f'''set -u
umask 077
# CL999G supplement 04/05, debug {TAG} poll (read-only): run state, NA / skip records and failure of {CASE}_{TAG}.
echo "241 clock: $(date '+%F %T %z')"
nvidia-smi --query-gpu=index,memory.used,utilization.gpu --format=csv
free -g | head -2
df -Pk /home | tail -1
J=/home/thsxw/cl999_glue_rehearsal/join_build
PY=/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python
D=$J/g4_03/dbg
ps -o pid,etime,rss,cmd -u thsxw | grep -v grep | grep "code_g4_{TAG}/join_entry" | cut -c1-160 || true
cat "$D/{CASE}_{TAG}.out"
"$PY" -I -B "$J/code_g4_{TAG}/dbg_g4.py" "$D/{CASE}_{TAG}" </dev/null
echo "== 64-hex names in /home/thsxw: $(ls /home/thsxw | grep -cE '^[0-9a-f]{{64}}$')"
echo "== end $(date '+%F %T %z')"
'''
pout = S04 / 'launch' / ('g4_dbgpoll_%s_241.sh' % TAG)
with open(pout, 'x', newline='\n', encoding='ascii') as handle:
    handle.write(poll)
print('wrote', out.name, hashlib.sha256(out.read_bytes()).hexdigest(), pout.name, 'tar', tar_sha)
