"""Count, per section of the saved util_survey_01 output (sections start with '== <model> <seed> <file>'), the
lines that name a selection field: 'chosen', 'inner_U', 'per_fold' (research 11, 2026-12-26; PC only, reads one file).
usage: python -I -B util_sections_01.py <util_survey_01_call01.txt>"""
import hashlib
import sys

raw = open(sys.argv[1], 'rb').read()
print('FILE', sys.argv[1], hashlib.sha256(raw).hexdigest())
sec, cnt = None, {}
for line in raw.decode('gbk').splitlines():
    if line.startswith('== '):
        sec = ' '.join(line.split()[1:4])
        cnt[sec] = [0, 0, 0, 0]
        continue
    if sec is None:
        continue
    c = cnt[sec]
    c[0] += 1
    c[1] += 'chosen' in line
    c[2] += 'inner_U' in line
    c[3] += 'per_fold' in line
for s, c in cnt.items():
    print('SECTION %s lines=%d chosen=%d inner_U=%d per_fold=%d' % (s, c[0], c[1], c[2], c[3]))
