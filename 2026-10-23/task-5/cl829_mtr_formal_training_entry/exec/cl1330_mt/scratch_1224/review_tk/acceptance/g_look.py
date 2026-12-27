"""What exit 0 can go with: the acceptance as the entry calls it (own process) on a seed whose F_gain is wrong and whose F_pick is not there. Usage: g_look.py <folder of b_mutate.py>"""
import subprocess, sys
from pathlib import Path
W = r'D:\Codex\2026-10-23\task-5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_two_kept\code'
f = Path(sys.argv[1])
p = subprocess.run([sys.executable, '-B', '-s', W + r'\check_records42.py', str(f)], capture_output=True, text=True)
out = p.stdout.splitlines()
print('exit', p.returncode, '|', out[0], '|', out[-1], '| lines', len(out), '| about the two:', [(k, x) for k, x in enumerate(out) if 'F_gain' in x or 'F_pick' in x])
