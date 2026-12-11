"""CL1001 supplement 01: write the 241 setup script for /home/thsxw/cl1001_placebo_rehearsal_01 (ssh_log.py --script):
nvidia-smi, df (stop below twice the planned 1 GB), mkdir the root (must be absent), place the given small files
(each < 512 KiB; written only if absent, then verified), and print read-only digests of the 06 rehearsal inputs.
usage: python -B gen_setup_placebo_241.py TAG FILE [FILE ...]   -> records/setup_placebo_<TAG>_241.sh"""
import base64
import hashlib
import sys
from pathlib import Path

REC = Path(__file__).resolve().parents[1] / 'records'
tag, files = sys.argv[1], [Path(p) for p in sys.argv[2:]]
root = '/home/thsxw/cl1001_placebo_rehearsal_01'
lines = ['set -eu', 'nvidia-smi --query-gpu=index,utilization.gpu,memory.used --format=csv,noheader', "date '+%F %T %z'",
         "free=$(df -B1 --output=avail /home | tail -1 | tr -d ' '); echo avail=$free",
         '[ "$free" -gt 2000000000 ] || { echo STOP: df; exit 3; }',
         f'umask 077; if [ -e {root} ]; then echo root exists; else mkdir {root}; fi', f'mkdir -p {root}/exec']
for f in files:
    data = f.read_bytes()
    assert len(data) < 512 * 1024, f
    sha = hashlib.sha256(data).hexdigest()
    target = f'{root}/exec/{f.name}'
    lines += [f'if [ -e {target} ]; then echo "{sha}  {target}" | sha256sum -c - || {{ echo STOP: different file exists {target}; exit 5; }}; else',
              f"base64 -d > {target} <<'B64'", base64.b64encode(data).decode(), 'B64', 'fi',
              f'echo "{sha}  {target}" | sha256sum -c -']
lines += ['echo "== read-only digests of the 06 rehearsal inputs"',
          'R=/home/thsxw/cl812_s06_rehearsal_01/dec05_pair_01/run',
          'sha256sum $R/synthetic.h5 $R/score.primary/formal/RECEIPT.json /home/thsxw/cl812_s06_production_01/groups.json /home/thsxw/cl131/cl149_gate/ego_scorer.py',
          'grep -o \'"h5_sha256": "[0-9a-f]*"\' $R/base.json', 'cat $R/score.primary/formal/RECEIPT.json; echo',
          'grep -o \'"groups": {[^}]*}\' $R/base.json', 'echo SETUP_OK']
out = REC / f'setup_placebo_{tag}_241.sh'
with out.open('x', newline='\n') as h:
    h.write('\n'.join(lines) + '\n')
print(out.name, hashlib.sha256(out.read_bytes()).hexdigest(), [f.name for f in files])
