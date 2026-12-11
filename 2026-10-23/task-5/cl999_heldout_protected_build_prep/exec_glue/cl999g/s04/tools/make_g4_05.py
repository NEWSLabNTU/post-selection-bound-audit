"""CL999G supplement 04: build launch/g4_05_deploy_selftest_241.sh.

Deploys (base64 tar, every file digest-checked after extraction; stops if any target exists):
  join_build/code_g4/  own code + ho7b_join_reader.py (e0839712)
  join_build/bound/    postlabel_analysis, day_bands, bands, postlabel, cl485_core, cl474_core (unchanged copies)
  W/code_g1/inputs/    stat_inference.py and cl162/{__init__,core,report}.py (supplement 04: copies to code_g1/inputs)
then runs, on 241, the syntax and name checks and selftest_g4.py (synthetic arrays only).  No label, no H5.
usage: python -I -B make_g4_05.py T5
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
FILES = [('code_g4/' + n, S04 / 'code' / n) for n in OWN]
FILES += [('code_g4/ho7b_join_reader.py', G / 'code' / 'ho7b_join_reader.py'),
          ('code_g4/syntax_check_01.py', G / 'tools' / 'syntax_check_01.py')]
FILES += [('bound/postlabel_analysis.py', T5 / 'cl965_heldout7b_apply_entry' / 'exec2' / 'postlabel_analysis.py'),
          ('bound/day_bands.py', T5 / 'cl965_heldout7b_apply_entry' / 'exec2' / 'day_bands.py'),
          ('bound/bands.py', T5 / 'cl949_heldout_v1_1_scripts' / 'exec_r2' / 'bands.py'),
          ('bound/postlabel.py', T5 / 'cl949_heldout_v1_1_scripts' / 'exec_r2' / 'postlabel.py'),
          ('bound/cl485_core.py', T5 / 'cl488_projection_sign_core' / 'cl485_core.py'),
          ('bound/cl474_core.py', T5 / 'cl474_projection_sign_deletion_minade6' / 'code' / 'cl474_core.py')]
FILES += [('inputs/stat_inference.py', T5 / 'cl162_policy_pipeline_code' / 'code' / 'inputs' / 'stat_inference.py')]
FILES += [('inputs/cl162/%s' % n, T5 / 'cl162_policy_pipeline_code' / 'code' / 'cl162' / n)
          for n in ('__init__.py', 'core.py', 'report.py')]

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


def final(arc):
    top, rest = arc.split('/', 1)
    return {'code_g4': '$J/code_g4/', 'bound': '$J/bound/', 'inputs': '$W/code_g1/inputs/'}[top] + rest


checks = '\n'.join('test "$(sha256sum -- "%s" | cut -d" " -f1)" = %s || { echo "MISMATCH %s"; bad=1; }'
                   % (final(a), s, a) for s, a in sums)
script = f'''set -u
umask 077
# CL999G supplement 04/05, g4_05: deploy code_g4, bound/, W/code_g1/inputs (digest-checked); syntax, names, selftest.
# Synthetic arrays only.  Reads no label, no H5, no cache.
echo "241 clock: $(date '+%F %T %z')"
nvidia-smi --query-gpu=index,memory.used,utilization.gpu --format=csv
free -g | head -2
df -Pk /home | tail -1
avail=$(df -Pk /home | tail -1 | awk '{{print $4}}')
test "$avail" -gt 104857600 || {{ echo "less than 100 GiB free on /home, stop"; exit 4; }}
J=/home/thsxw/cl999_glue_rehearsal/join_build
W=/home/thsxw/cl999_ho7b_decision
R3=$W/code_r3
PY=/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python
for t in "$J/code_g4" "$J/bound" "$J/stage_g4_05" "$W/code_g1/inputs" "$J/g4"; do
  if test -e "$t"; then echo "target exists: $t, stop"; exit 4; fi
done
mkdir "$J/stage_g4_05"
base64 -d > "$J/stage_g4_05/g4_05.tar" <<'B64'
{payload}B64
test "$(sha256sum -- "$J/stage_g4_05/g4_05.tar" | cut -d" " -f1)" = {tar_sha} || {{ echo "tar MISMATCH, stop"; exit 4; }}
echo "tar {tar_sha[:8]} MATCH ({len(blob)} bytes)"
tar -x -f "$J/stage_g4_05/g4_05.tar" -C "$J/stage_g4_05" --no-same-owner
mkdir "$J/code_g4" "$J/bound" "$W/code_g1/inputs" "$W/code_g1/inputs/cl162"
cp -p "$J/stage_g4_05/code_g4/"*.py "$J/code_g4/"
cp -p "$J/stage_g4_05/bound/"*.py "$J/bound/"
cp -p "$J/stage_g4_05/inputs/stat_inference.py" "$W/code_g1/inputs/"
cp -p "$J/stage_g4_05/inputs/cl162/"*.py "$W/code_g1/inputs/cl162/"
bad=0
{checks}
test "$bad" = 0 || {{ echo "deploy digest MISMATCH, stop"; exit 4; }}
echo "deploy {len(sums)} files MATCH"
ls -la "$J/code_g4" "$J/bound" "$W/code_g1/inputs" "$W/code_g1/inputs/cl162"
echo "== syntax"; "$PY" -I -B "$J/code_g4/syntax_check_01.py" "$J/code_g4" </dev/null; echo "syntax rc $?"
echo "== names"; "$PY" -I -B "$J/code_g4/names_check_g4.py" "$J/code_g4" </dev/null; echo "names rc $?"
echo "== strace"; command -v strace
echo "== selftest"; "$PY" -I -B "$J/code_g4/selftest_g4.py" "$J/code_g4" "$R3" "$J/bound" "$W/code_g1/inputs" </dev/null
echo "selftest rc $?"
echo "== end $(date '+%F %T %z')"
'''
out = S04 / 'launch' / 'g4_05_deploy_selftest_241.sh'
with open(out, 'x', newline='\n', encoding='ascii') as handle:
    handle.write(script)
print('wrote', out.name, hashlib.sha256(out.read_bytes()).hexdigest(), 'tar', tar_sha, 'files', len(sums))
for s, a in sums:
    print(s, a)
