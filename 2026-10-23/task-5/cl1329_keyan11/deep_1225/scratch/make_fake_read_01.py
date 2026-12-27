"""Own tooling (research 11, 2026-12-25): assemble the fixture outputs of test_deep_02 run01 (t1_fix/r02) into the
text layout of deep_read_01.sh, to test the parsing of deep_check_01.py.  Writes one new file.
usage: python -I -B make_fake_read_01.py <r02 folder> <out file>"""
import hashlib, re, sys
from pathlib import Path

R = Path(sys.argv[1])
M4 = ('NDPNet', 'DenseTNT', 'AutoBot', 'Wayformer')
ST = re.compile(r'^(LED|STOP|ERROR|OPEN_CHECK|PROGRAM|SELFTEST [0-9]|PROBE)| \| ')
DTS = re.compile(r'^(DT_FILE|MERGE|STOP|ERROR|OPEN_CHECK|PROGRAM|SELFTEST [0-9]|PROBE)')
rd = lambda p: (R / p).read_text(encoding='utf-8').replace('\r', '').splitlines()
o = ['STEP host fixture', 'LOAD 0']
for f in ('selftest.rc', 'rec.rc'):
    o.append('ADMIN %s 0' % f)
for m in M4:
    o.append('ADMIN K_%s 2' % m)
    o += ['ADMIN led_%s_%d.rc 0' % (m, k) for k in range(2)]
    o.append('ADMIN merge_%s.rc 0' % m)
o.append('== run.txt')
o.append('== selftest')
o += [l for l in rd('v1.txt') if not l.startswith('SELFTEST PASS')]
o.append('== led status')
for m in M4:
    for k in range(2):
        o.append('-- led_%s_%d.txt' % (m, k))
        o += [l[:400] for l in rd('v3_%s_%d.txt' % (m, k)) if ST.search(l)]
o.append('== rec')
o += rd('v2.txt')
for m in ('NDPNet', 'AutoBot', 'Wayformer'):
    o.append('== merge %s' % m)
    o += [l for l in rd('v3_%s_merge.txt' % m) if not l.startswith('SELFTEST PASS')]
o.append('== merge DenseTNT (status only)')
o += [l for l in rd('v3_DenseTNT_merge.txt') if DTS.search(l)]
o.append('== densetnt files')
for name, p in (('rec.txt', 'o_rec/densetnt/rec.txt'), ('merge_densetnt.txt', 'o_led/densetnt/merge_densetnt.txt')):
    b = (R / p).read_bytes()
    o.append('DT %s 600 thsxw %d %s' % (name, len(b), hashlib.sha256(b).hexdigest()))
o += ['DIR 700 thsxw /w', 'DIR 700 thsxw /w/out', 'DIR 700 thsxw /w/out/densetnt']
o.append('CHUNKS 8 MODES       8 600 ')
o.append('DATE fixture')
with open(sys.argv[2], 'x', encoding='utf-8', newline='\n') as f:
    f.write('\n'.join(o) + '\n')
print('WROTE', sys.argv[2], len(o))
