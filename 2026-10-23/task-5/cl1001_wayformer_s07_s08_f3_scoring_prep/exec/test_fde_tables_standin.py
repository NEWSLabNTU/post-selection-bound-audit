"""Stand-in test of fde_tables.py: take the synthetic rehearsal's FDE SUMMARY printed in an ssh_log stdout, write three
copies with seeds 06/07/08 into a scratch directory, run fde_tables.py on them, and check the output exists and the
seed-06 S0 day-equal ADE cell equals the printed value. Synthetic numbers only.
usage: python -B test_fde_tables_standin.py SSH_LOG_STDOUT SCRATCH_DIR"""
import hashlib
import json
import re
import subprocess
import sys
from pathlib import Path

src, scratch = Path(sys.argv[1]), Path(sys.argv[2])
scratch.mkdir()
text = src.read_bytes().decode('utf-8')
m = re.search(r'^SUMMARY [0-9a-f]{64} (\{.*\})$', text.split('== TEST_FDE.out', 1)[1], re.M)
base = json.loads(m.group(1))
argv = []
for seed in (20261006, 20261007, 20261008):
    d = dict(base, seed=seed)
    p = scratch / f'SUMMARY_{seed}.json'
    p.write_bytes(json.dumps(d).encode())
    argv += [str(p), hashlib.sha256(p.read_bytes()).hexdigest()]
out = scratch / 'TABLES.md'
r = subprocess.run([sys.executable, '-B', str(Path(__file__).with_name('fde_tables.py')), str(out)] + argv,
                   capture_output=True, text=True, encoding='utf-8')
print(r.stdout, r.stderr)
cell = f"{base['S0']['a_top1_ade_mm_day_equal']:.3f}"
body = out.read_text(encoding='utf-8')
ok = r.returncode == 0 and cell in body and body.count('| S0（原生） |') == 6
print('RESULT fde_tables_standin', 'PASS' if ok else 'FAIL', cell)
