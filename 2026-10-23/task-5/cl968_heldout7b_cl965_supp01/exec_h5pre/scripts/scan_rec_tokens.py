"""Count recording-shaped tokens (YYYY.MM.DD.HH.MM.SS_veh-N) per saved console file; prints counts only, never the tokens.
usage: python -I -B scan_rec_tokens.py <out file (new)> <console file> [...]
Not to be given records/r2_243_console.txt (supplement 01 section 1 item 2: lines 317-361 are not reopened).
Expected: 0 in every file given (those outputs passed through the name filter, or, for 241, list only CL133 code/src).
Self-test first: a synthetic token must count 1, a masked <REC> must count 0; exit 3 if not.
"""
import os, re, sys

PAT = re.compile(r'\d{4}\.\d{2}\.\d{2}\.\d{2}\.\d{2}\.\d{2}_veh-\d+')
if PAT.findall('x/2000.01.01.00.00.00_veh-0_1.db') != ['2000.01.01.00.00.00_veh-0'] or PAT.findall('x/<REC>_1.db'):
    print('SELFTEST FAIL'); sys.exit(3)
out, files = sys.argv[1], sys.argv[2:]
if os.path.exists(out):
    print('STOP: output exists'); sys.exit(2)
if any(os.path.basename(f) == 'r2_243_console.txt' for f in files):
    print('STOP: r2_243_console.txt is not to be reopened'); sys.exit(2)
res, bad = ['SELFTEST PASS'], 0
for f in files:
    n = len(PAT.findall(open(f, encoding='utf-8-sig', errors='replace').read()))
    bad += n != 0
    res.append('%s %s | observed tokens: %d | expected: 0' % ('PASS' if n == 0 else 'FAIL', os.path.basename(f), n))
res.append('files: %d, failures: %d' % (len(files), bad))
open(out, 'w', encoding='utf-8').write('\n'.join(res) + '\n')
print('\n'.join(res))
sys.exit(1 if bad else 0)
