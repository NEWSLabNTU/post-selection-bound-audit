"""Build scripts/readback0607_final_01.sh from the 08 final readback (dense08_ledger/scripts_r2/readback08_root.sh).
The Python body is the 08 one with three replacements: ledger path, immutable open, script name. It goes to the interpreter
with -c instead of a here-document, so the shell has no reason to make a temporary file. Around it: listing and stat before and after."""
import shlex
from pathlib import Path
H = Path(__file__).resolve().parent.parent
src = (H.parent / 'dense08_ledger/scripts_r2/readback08_root.sh').read_bytes().decode().replace('\r\n', '\n')
head, body = src.split("<<'PY'\n"); body = body.split('\nPY\n')[0] + '\n'
for old, new in (("db = N / ('ledger_densetnt_%d' % SEED) / 'predictions.sqlite'", "db = W / ('ledger_densetnt_%d' % SEED) / 'predictions.sqlite'"),
                 ("'?mode=ro'", "'?mode=ro&immutable=1'"), ("script='readback08_root.sh'", "script='readback0607_final_01.sh'")):
    assert body.count(old) == 1, old; body = body.replace(old, new)
env = [l for l in head.splitlines() if l.startswith('export ')]; assert len(env) == 1
text = f'''nvidia-smi --query-gpu=uuid,memory.free,memory.used,utilization.gpu --format=csv,noheader
# CL1092 section 3: read-only readback of the first window of the finished 06 or 07 ledger, opened read-only and immutable.
# Built by tools/make_script.py from the 08 final readback; CPU only, no label, no file made or changed.
set -eu
case "$1" in 20261006|20261007) ;; *) exit 2;; esac
W=/mnt/p5plus/thsxw/ndpnet_densetnt_evalprep_20261203
D=$W/ledger_densetnt_$1
{env[0]}
cd "$W/entry"
echo "NOW $(date -Is) HOST $(hostname) SEED $1"
ls -la --time-style=full-iso "$D" | sed 's/^/BEFORE_LS /'
echo "BEFORE $(stat -c '%s %y %n' "$D/predictions.sqlite")"
nice -n 19 "$W/venv/bin/python" -B -c {shlex.quote(body)} "$1"
echo "AFTER $(stat -c '%s %y %n' "$D/predictions.sqlite")"
ls -la --time-style=full-iso "$D" | sed 's/^/AFTER_LS /'
echo "END $(date -Is)"
'''
(H / 'scripts/readback0607_final_01.sh').open('xb').write(text.encode()); print(len(text))
