"""Write remote/deploy_02.sh: place the package on 142 in new folders only, check digests, resolve the configuration with the entry's own code, test the
auto-resume bindings, rehearse the chain with stand-ins.  Starts nothing, places no release file, deletes nothing.  Sends nothing itself.
Reads on the training disk are small (a few MB) and run at idle disk priority, because seed 07 may still be training.
usage: python -B tools/build_deploy.py"""
import base64
import hashlib
import io
import json
import sys
import tarfile
from pathlib import Path

N = Path(__file__).resolve().parents[1]
X = N.parent
sha = lambda b: hashlib.sha256(b).hexdigest()
out = N / 'remote/deploy_02.sh'
if out.exists():
    sys.exit('exists')
ctl = {p.name: p.read_bytes() for p in sorted((N / 'package/control').iterdir())}
prog = {p.relative_to(N / 'package/prog').as_posix(): p.read_bytes() for p in sorted((N / 'package/prog').rglob('*')) if p.is_file()}
facts = json.loads(prog['facts/CHAIN_FACTS.json'])
if facts['installed'] != {'/tmp3/thsxw_mtr_formal/control/cl829-mtr-nuplan-s20261008-gpu1/' + n: sha(b) for n, b in ctl.items()}:
    sys.exit('REFUSED: the chain facts do not name the files of package/control')
watcher = sha((X / 'mtr0708_autoresume_20261212/tools/auto_resume_142.py').read_bytes())


def tar(files):
    b = io.BytesIO()
    with tarfile.open(fileobj=b, mode='w:gz') as t:
        for n in sorted(files):
            i = tarfile.TarInfo(n)
            i.size, i.mode = len(files[n]), 0o644
            t.addfile(i, io.BytesIO(files[n]))
    s = base64.b64encode(b.getvalue()).decode()
    return '\n'.join(s[k:k + 76] for k in range(0, len(s), 76))


def sums(files):
    return '\n'.join('%s  %s' % (sha(v), k) for k, v in sorted(files.items()))


out.write_bytes(('''nvidia-smi --query-gpu=index,uuid,memory.used,utilization.gpu --format=csv,noheader
# Seed 08 attempt a0002: place and check the package.  Starts no training, arms nothing, changes no existing file.
set -euo pipefail
umask 022
R=/tmp3/thsxw_mtr_formal
B=$R/mtr08_gpu1_20261219
K=$R/control/cl829-mtr-nuplan-s20261008-gpu1
OLD=$R/runs/cl829-mtr-nuplan-s20261008-a0001
A=/home/thsxw/labdrive_home/mtr_formal/nuplan/20261008
date -Is
for d in "$B" "$K" "$R/runs/cl829-mtr-nuplan-s20261008-a0002" "$R/tmp-n08-a2" "$A/a0002"; do test ! -e "$d"; done
before() { stat -c '%%n %%s %%Y' $OLD/checkpoints/* $OLD/RUN_LINEAGE.jsonl $OLD/runs/*/run_end_record.json $R/control/cl829-mtr-nuplan-s20261008/*.json* $R/control/cl829-mtr-nuplan-s20261008/*.py $A/epoch*; }
WAS=$(before)
echo "$WAS"
mkdir -m 755 "$B" "$K"
base64 -d <<'B64' | tar -xzf - -C "$K"
%s
B64
base64 -d <<'B64' | tar -xzf - -C "$B"
%s
B64
(cd "$K" && sha256sum -c - <<'S'
%s
S
)
(cd "$B" && sha256sum -c - <<'S'
%s
S
)
echo "%s  $R/mtr0708_resume/package_r1/tools/auto_resume_142.py" | sha256sum -c
export CUDA_VISIBLE_DEVICES= OMP_NUM_THREADS=2
ionice -c3 nice -n19 /home/thsxw/cl464/venv310/bin/python -B $B/parse_a0002.py --entry $R/nuplan_short_20261202_a/entry --config $K/MTR_NUPLAN_S20261008_A0002.json --sha256 %s
ionice -c3 nice -n19 /usr/bin/python3 -I -S -B $R/mtr0708_resume/package_r1/tools/auto_resume_142.py --facts $B/facts/FACTS_S08_A0002.json --facts-sha256 %s --check | tee /dev/stderr | grep -q '"paths_equal_config": true'
nice -n19 /usr/bin/python3 -I -S -B $B/rehearse_chain08.py $B/chain_mtr08_gpu1.py $B/rehearsal_01
if [ "$WAS" = "$(before)" ]; then echo OLD_ATTEMPT_UNCHANGED; else echo OLD_ATTEMPT_DIFFERS; exit 6; fi
ls -la --time-style=+%%m-%%dT%%H:%%M:%%S "$K" "$B" "$A" "$A/a0002"
tail -n 1 $R/mtr0708_resume/state_07/watch.log | cut -c1-300
date -Is
echo DEPLOY_A0002_DONE
''' % (tar(ctl), tar(prog), sums(ctl), sums(prog), watcher, sha(ctl['MTR_NUPLAN_S20261008_A0002.json']), sha(prog['facts/FACTS_S08_A0002.json']))).encode())
print(sha(out.read_bytes()), 'remote/deploy_02.sh', len(out.read_bytes()))
