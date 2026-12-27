"""Write remote/test_stage_b_tmux_start.sh and _read.sh: place two files in the rehearsal folder on 142 and run test_stage_b_tmux_142.py there.
usage: python -B build_test_tmux_142.py"""
import base64
import hashlib
from pathlib import Path

RS = Path(__file__).resolve().parents[1]
put = ''
for n in ('build_stage_b_r3.py', 'test_stage_b_tmux_142.py'):
    b = (RS / 'tools' / n).read_bytes()
    put += "base64 -d > $W/stageb/%s <<'B64'\n%s\nB64\necho \"%s  $W/stageb/%s\" | sha256sum -c\n" % (n, base64.encodebytes(b).decode().strip(), hashlib.sha256(b).hexdigest(), n)
head = '''nvidia-smi --query-gpu=index,memory.used,utilization.gpu --format=csv
# CL1110 section 4 point 1: the tmux start of step B, rehearsed on 142's CPU inside the rehearsal folder only.  No GPU, no real training touched.
set -euo pipefail
umask 077
W=/tmp3/thsxw_cl1103_rehearsal_20261213
date -Is
'''
call = 'nice -n 19 ionice -c 3 /usr/bin/python3 -I -S -B $W/stageb/test_stage_b_tmux_142.py %s --exec $W/exec --work $W/cl1103_rehearsal_03 || true\n'
for what, text in (('start', head + 'test ! -e $W/stageb\nmkdir $W/stageb\n' + put + call % 'start'), ('read', head + call % 'read' + 'pgrep -af thsxw_cl1103_rehearsal || echo no_rehearsal_process\ntail -n 1 /tmp3/thsxw_mtr_formal/runs/cl829-mtr-nuplan-s20261008-a0001/runs/*/timing_rank0.jsonl | cut -c1-160\n')):
    b = (text + 'date -Is\necho TEST_%s_DONE\n' % what.upper()).encode()
    (RS / ('remote/test_stage_b_tmux_%s.sh' % what)).write_bytes(b)
    print(hashlib.sha256(b).hexdigest(), what)
