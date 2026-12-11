nvidia-smi -L
set -euo pipefail
/usr/bin/python3 -I -S -B - <<'PY'
import os
import subprocess

receiver = '/tmp3/thsxw_cl722_supp06_20261129/relay_receipt_142_r3.py'
rows = subprocess.check_output(['ps', '-u', str(os.getuid()), '-o', 'pid=,args='], text=True)
bound = [row for row in rows.splitlines() if (' ' + receiver + ' ') in row]
if bound:
    raise ValueError('Prior relay receiver still running: ' + ', '.join(row.split()[0] for row in bound))
print('SUPP12_R3_RECEIVER_QUIET')
PY
