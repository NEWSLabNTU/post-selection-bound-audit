"""CL999G supplement 04: build launch/g4_25_deploy05_chain_241.sh (fourth deploy (after debug run A_04 passed) after the #6526, #6531 and #6538 failures and debug run A_04).

The first run's join_build/code_g4 and join_build/g4 are kept unchanged as its record.  This script:
  - deploys the own code (join_entry v03, rehearse_g4 v03, join_labels v02, join_supp v02, handcheck_g4 v02, selftest_g4 v02; the rest unchanged) + reader into join_build/code_g4_05,
    every file digest-checked; stops if the target exists;
  - re-checks the digests of join_build/bound and W/code_g1/inputs deployed at #6525 (not redeployed);
  - runs syntax, names and selftest on 241, then starts (nohup, working directory join_build) the chain
    make_standins -> rehearse -> handcheck with ROOT join_build/g4_05 and output join_build/g4_05_chain.out.
usage: python -I -B make_g4_25.py T5
"""

import base64
import hashlib
import io
import sys
import tarfile
from pathlib import Path

T5 = Path(sys.argv[1])
G = T5 / 'cl999_heldout_protected_build_prep' / 'exec_glue' / 'cl999g'
S04 = G / 's04'
OWN = ['join_entry.py', 'join_labels.py', 'join_registered.py', 'join_stats.py', 'join_supp.py', 'make_standins_g4.py',
       'rehearse_g4.py', 'wrapper_g4.py', 'handcheck_g4.py', 'selftest_g4.py', 'names_check_g4.py',
       'check_real_bindings.py']
FILES = [(n, S04 / 'code' / n) for n in OWN]
FILES += [('ho7b_join_reader.py', G / 'code' / 'ho7b_join_reader.py'),
          ('syntax_check_01.py', G / 'tools' / 'syntax_check_01.py')]
KEPT = [('$J/bound/postlabel_analysis.py', T5 / 'cl965_heldout7b_apply_entry' / 'exec2' / 'postlabel_analysis.py'),
        ('$J/bound/day_bands.py', T5 / 'cl965_heldout7b_apply_entry' / 'exec2' / 'day_bands.py'),
        ('$J/bound/bands.py', T5 / 'cl949_heldout_v1_1_scripts' / 'exec_r2' / 'bands.py'),
        ('$J/bound/postlabel.py', T5 / 'cl949_heldout_v1_1_scripts' / 'exec_r2' / 'postlabel.py'),
        ('$J/bound/cl485_core.py', T5 / 'cl488_projection_sign_core' / 'cl485_core.py'),
        ('$J/bound/cl474_core.py', T5 / 'cl474_projection_sign_deletion_minade6' / 'code' / 'cl474_core.py'),
        ('$W/code_g1/inputs/stat_inference.py', T5 / 'cl162_policy_pipeline_code' / 'code' / 'inputs' / 'stat_inference.py')]
KEPT += [('$W/code_g1/inputs/cl162/%s' % n, T5 / 'cl162_policy_pipeline_code' / 'code' / 'cl162' / n)
         for n in ('__init__.py', 'core.py', 'report.py')]


def sha(p):
    return hashlib.sha256(p.read_bytes()).hexdigest()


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
checks += '\n' + '\n'.join('test "$(sha256sum -- "%s" | cut -d" " -f1)" = %s || { echo "MISMATCH %s"; bad=1; }'
                           % (t, sha(src), t) for t, src in KEPT)
script = f'''set -u
umask 077
# CL999G supplement 04/05, g4_25: fourth deploy (after debug run A_04 passed) (join_entry v03, rehearse_g4 v03, join_labels v02, join_supp v02, handcheck_g4 v02, selftest_g4 v02) into join_build/code_g4_05; bound/
# and code_g1/inputs re-checked by digest; syntax, names, selftest; then the chain in the background with working
# directory join_build and ROOT join_build/g4_05.  Synthetic labels only; no real held-out H5.
echo "241 clock: $(date '+%F %T %z')"
nvidia-smi --query-gpu=index,memory.used,utilization.gpu --format=csv
free -g | head -2
df -Pk /home | tail -1
avail=$(df -Pk /home | tail -1 | awk '{{print $4}}')
test "$avail" -gt 104857600 || {{ echo "less than 100 GiB free on /home, stop"; exit 4; }}
J=/home/thsxw/cl999_glue_rehearsal/join_build
W=/home/thsxw/cl999_ho7b_decision
R3=$W/code_r3
P=/home/thsxw/cl999_glue_rehearsal/r2/private
I=/home/thsxw/cl131/cl965_apply_entry/stage1_r2_retry/input
PY=/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python
C=$J/code_g4_05
cd "$J" || exit 4
echo "working directory $(pwd)"
for t in "$C" "$J/stage_g4_25" "$J/g4_05" "$J/g4_05_chain.out" "$J/g4_05_chain.sh"; do
  if test -e "$t"; then echo "target exists: $t, stop"; exit 4; fi
done
mkdir "$J/stage_g4_25" "$C"
base64 -d > "$J/stage_g4_25/g4_25.tar" <<'B64'
{payload}B64
test "$(sha256sum -- "$J/stage_g4_25/g4_25.tar" | cut -d" " -f1)" = {tar_sha} || {{ echo "tar MISMATCH, stop"; exit 4; }}
echo "tar {tar_sha[:8]} MATCH ({len(blob)} bytes)"
tar -x -f "$J/stage_g4_25/g4_25.tar" -C "$C" --no-same-owner
bad=0
{checks}
test "$bad" = 0 || {{ echo "digest MISMATCH, stop"; exit 4; }}
echo "deploy {len(sums)} files MATCH; kept {len(KEPT)} bound/inputs files MATCH"
echo "== syntax"; "$PY" -I -B "$C/syntax_check_01.py" "$C" </dev/null | tail -1
echo "== names"; "$PY" -I -B "$C/names_check_g4.py" "$C" </dev/null | tail -1
echo "== selftest"; "$PY" -I -B "$C/selftest_g4.py" "$C" "$R3" "$J/bound" "$W/code_g1/inputs" </dev/null | tail -1
cat > "$J/g4_05_chain.sh" <<CHAIN
set -u
umask 077
cd "$J" || exit 4
echo "chain start \\$(date '+%F %T %z') in \\$(pwd)"
"$PY" -I -B "$C/make_standins_g4.py" "$R3" "$P" /home/thsxw/cl131 "$I" "$J/bound" "$W/code_g1/inputs" "$J/g4_05" </dev/null
rc=\\$?; echo "make_standins rc \\$rc \\$(date '+%F %T %z')"; test \\$rc = 0 || exit \\$rc
"$PY" -I -B "$C/rehearse_g4.py" "$C" "$J/g4_05" "$PY" </dev/null
rc=\\$?; echo "rehearse rc \\$rc \\$(date '+%F %T %z')"
"$PY" -I -B "$C/handcheck_g4.py" "$J/g4_05" </dev/null
echo "handcheck rc \\$? \\$(date '+%F %T %z')"
echo "chain end \\$(date '+%F %T %z')"
CHAIN
sha256sum -- "$J/g4_05_chain.sh"
cat "$J/g4_05_chain.sh"
nohup setsid bash "$J/g4_05_chain.sh" > "$J/g4_05_chain.out" 2>&1 < /dev/null &
echo "started pid $!"
sleep 5
ps -o pid,ppid,etime,cmd -u thsxw | grep -v grep | grep "g4_05_chain\\|make_standins_g4" | cut -c1-200 || true
head -5 "$J/g4_05_chain.out"
echo "== end $(date '+%F %T %z')"
'''
out = S04 / 'launch' / 'g4_25_deploy05_chain_241.sh'
with open(out, 'x', newline='\n', encoding='ascii') as handle:
    handle.write(script)
print('wrote', out.name, hashlib.sha256(out.read_bytes()).hexdigest(), 'tar', tar_sha, 'files', len(sums))
for s, a in sums:
    print(s, a)
