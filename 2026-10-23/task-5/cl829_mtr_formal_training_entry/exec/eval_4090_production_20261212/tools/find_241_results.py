"""Result lines of my own 241 calls of 12-12 (ssh_log 6900-6966).  usage: python -B tools/find_241_results.py"""
import re
import sys
from pathlib import Path

sys.stdout.reconfigure(encoding='utf-8', errors='backslashreplace')
LOG = Path(__file__).resolve().parents[4] / 'cl131_post_seed2_tools/phase_b/ssh_log'
for n in range(6900, 6967):
    d = LOG / ('%d_10.4.42.241' % n)
    if not d.is_dir() or not re.search('cl829_mtr_(policy|scoring|input_split|label_join)|mtr_dev_input', (d / 'request.txt').read_text(encoding='utf-8', errors='replace')):
        continue
    lines = (d / 'stdout.txt').read_text(encoding='utf-8', errors='replace').splitlines()
    for i, x in enumerate(lines, 1):
        if re.search(r'(RESULT|SUMMARY|REHEARSAL|POLICY|OBS|DELTA|UNITS|overall|PORT|CHECK).*(PASS|FAIL|\d+/\d+)|all_pass|RC 0$', x) and not x.startswith('RESULT FAIL'):
            print(n, i, x[:190])
