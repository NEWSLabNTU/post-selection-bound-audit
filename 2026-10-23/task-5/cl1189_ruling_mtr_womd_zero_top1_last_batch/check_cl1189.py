"""CL1189: reviewer checks on the v3 zero programs and the r4 install files. Reads PC files only. usage: python -B chk1189.py EXEC_FOLDER OUT"""
import base64, difflib, hashlib, json, re, sys
from collections import Counter
from pathlib import Path
E = Path(sys.argv[1]); X = E / 'cl1172_r_full'; out = open(sys.argv[2], 'w', encoding='utf-8')
def say(*a):
    s = ' '.join(str(x) for x in a); print(s); out.write(s + '\n')
sha = lambda b: hashlib.sha256(b).hexdigest()
for p in ('v3/zero_share.py', 'v3/verify_zero_seg.py', 'v3/sum_zero_r2.py', 'v3/DIFF_zero_share.txt', 'v3/DIFF_verify_zero_seg.txt', 'install4/install_r4.sh', 'install4/resume_241_r4.sh', 'install4/arm_241_s08_r4.sh', 'install4/S08_PACKAGE_SHA256_R4.txt'):
    say('SHA', sha((X / p).read_bytes()), p)
s = (X / 'install4/install_r4.sh').read_text(encoding='utf-8')
for n in ('zero_share.py', 'verify_zero_seg.py'):
    b = re.search(r"base32 -d > %s\.r4tmp <<'NEW'\n(.*?)\nNEW" % re.escape(n), s, re.S).group(1)
    say('EMBEDDED', n, 'equals the v3 file:', base64.b32decode(b.replace('\n', '')) == (X / 'v3' / n).read_bytes())
    o, w = ((X / d / n).read_text(encoding='utf-8').splitlines() for d in ('v2', 'v3'))
    d = [l for l in difflib.unified_diff(o, w, lineterm='', n=0) if not l.startswith(('---', '+++', '@@'))]
    say('DIFF', n, 'old lines', sum(l[0] == '-' for l in d), 'new lines', sum(l[0] == '+' for l in d))
    for l in d: say('   ', l[:420])
say('SUM program unchanged from v2:', (X / 'v2/sum_zero_r2.py').read_bytes() == (X / 'v3/sum_zero_r2.py').read_bytes())
old = dict(l.split('  ')[::-1] for l in (X / 'install/S08_PACKAGE_SHA256_R3.txt').read_text().splitlines())
new = dict(l.split('  ')[::-1] for l in (X / 'install4/S08_PACKAGE_SHA256_R4.txt').read_text().splitlines())
say('S08 LIST files changed', sorted(k for k in new if k in old and new[k] != old[k]), 'added', sorted(set(new) - set(old)), 'gone', sorted(set(old) - set(new)))
for name in ('arm_241_s08', 'resume_241', 'install'):
    a, b = ((X / f).read_text(encoding='utf-8').splitlines() for f in ('install/%s_r3.sh' % name, 'install4/%s_r4.sh' % name))
    d = [l for l in difflib.unified_diff(a, b, lineterm='', n=0) if not l.startswith(('---', '+++', '@@')) and not re.fullmatch(r'[+-][A-Z2-7=]{20,}', l)]
    say('SCRIPT DIFF', name, 'r3 to r4, without the embedded text:', len(d), 'lines')
    if name == 'arm_241_s08':
        for l in d: say('   ', l[:420])
for f in sorted((E / 'cl1138_gpu1/s08_move_r2').glob('*')):
    if f.suffix in ('.py', '.sh'):
        for i, l in enumerate(f.read_text(encoding='utf-8').splitlines(), 1):
            if 'arm_241' in l or '_r3' in l or 'R3' in l: say('USES', f.name, i, l.strip()[:300])
W = {}; n = 0
for x in open(E / 'cl1186_run/records/CHECK_241_750.jsonl', encoding='utf-8'):
    d = json.loads(x); W[d['ordinal']] = d; n += 1
R = [(k, d['R'], d['V']['actions']) for k, d in sorted(W.items()) if d.get('R')]
last = lambda r: r['rows'] % 128 or 128
say('RECOUNT lines', n, 'windows', len(W), 'V passed', sum(d['V']['pass'] for d in W.values()), 'windows with N1 rows', len(R), 'ordinals', min(W), 'to', max(W))
fail = [(k, r) for k, r, a in R if r['max_six_m'] > 1e-3 or r['top1_differs'] > 0]
say('RECOUNT registered criterion not met in', len(fail), 'of', len(R), 'windows: six modes over 1e-3 m only', sum(r['max_six_m'] > 1e-3 and not r['top1_differs'] for _, r in fail), ', Top-1 only', sum(r['max_six_m'] <= 1e-3 for _, r in fail), ', both', sum(r['max_six_m'] > 1e-3 and r['top1_differs'] > 0 for _, r in fail))
say('RECOUNT lines whose stored pass flag differs from the registered criterion:', [(k, r['max_six_m'], r['top1_differs'], r['pass']) for k, r, a in R if r['pass'] != (r['max_six_m'] <= 1e-3 and not r['top1_differs'])])
say('RECOUNT windows with more than 128 N1 rows', sum(r['rows'] > 128 for _, r, a in R), 'of these with a first formal batch below 128 actions:', sum(r['rows'] > 128 and a < 128 for _, r, a in R))
say('RECOUNT windows with a difference above 1e-4 m in 64 queries', sum(r['rows_64_above_1e-4'] > 0 for _, r, a in R), 'of these exactly the rows of the last batch:', sum(r['rows_64_above_1e-4'] == last(r) for _, r, a in R), 'last batch of 128 rows among them:', sum(r['rows_64_above_1e-4'] > 0 and last(r) == 128 for _, r, a in R))
say('RECOUNT windows whose last batch has 128 rows', sum(last(r) == 128 for _, r, a in R), '; rows', sum(r['rows'] for _, r, a in R), '; rows of last batches in the windows not passed', sum(last(r) for _, r in fail))
out.close()
