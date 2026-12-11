"""CL436 supplement 10, listing S25: the figures the report cites, read from the saved raw files. It repeats no test.

A every script run through run_check.sh: digest before and after, exit code
B remote scripts: the file's digest now against the request digest the ssh log recorded when it was sent
C the fetched step outputs: compared, failed, digest
D the call counters: one line per process
E test 1 per run: scalars compared
F the harness: checks per class against the stored dev29 evidence; cohorts and their return codes
G files delivered earlier, recomputed
"""
import hashlib
import json
import pathlib
import re

S = pathlib.Path(__file__).resolve().parent.parent
R = S.parent
T5 = R.parent
X = S / 'records' / 'r32'
SSH = T5 / 'cl131_post_seed2_tools/phase_b/ssh_log'


def sha(p):
    return hashlib.sha256(p.read_bytes()).hexdigest()


def text(p):
    return p.read_text(encoding='utf-8', errors='replace')


print('## A runner records')
for p in sorted((S / 'records').glob('*.txt')):
    if p.name.startswith('S25_'):
        continue
    t = text(p)
    a, b = re.search(r'^script (\S+) sha256 before (\w+)', t, re.M), re.findall(r'^script sha256 after (\w+)', t, re.M)
    rc = re.findall(r'^===== end rc (\d+) (.*)$', t, re.M)
    if a and b and rc:
        print('%s | %s | %s | %s | rc %s | %s' % (p.name, a.group(1).split('/')[-1], a.group(2),
                                                'same after' if b[-1] == a.group(2) else 'DIFFERENT after', rc[-1][0], rc[-1][1]))

print('## B remote scripts')
sent = {}
for d in SSH.iterdir():
    m = d / 'meta.json'
    if d.is_dir() and m.is_file():
        meta = json.loads(text(m))
        sent.setdefault(meta.get('request_sha256'), []).append((meta['n'], str(meta['rc']), meta['start']))
for p in sorted((S / 'remote').glob('r*.sh')):
    print('%s | %s | sent %s' % (p.name, sha(p), sorted(sent.get(sha(p), []))))

print('## C step outputs')
for p in sorted((X / 't32/out').glob('*.txt')):
    m = re.findall(r'^## .*: compared (\d+), failed (\d+)\s*$', text(p), re.M)
    n_ok = len(re.findall(r'^ok  ', text(p), re.M))
    n_fail = len(re.findall(r'^FAIL', text(p), re.M))
    print('%s | %s | ok lines %d, FAIL lines %d | %s' % (
        p.name, 'compared %s, failed %s' % m[-1] if m else 'runner output', n_ok, n_fail, sha(p)))
log = text(X / 't32.log')
print('master log | steps rc 0: %d | steps started: %d | STOP lines %d' % (
    len(re.findall(r'end \S+ rc 0$', log, re.M)), len(re.findall(r' start \S+$', log, re.M)), len(re.findall(r'^STOP', log, re.M))))

print('## D call counters')
procs = bad = 0
for p in sorted((X / 't32/runs').glob('*/count_*.json')):
    rec = json.loads(text(p))
    scopes = {k: v for k, v in rec['counts'].items() if k != 'host'}
    inside = sum(n for v in scopes.values() for k, n in v.items() if k != 'analysis_calls')
    other = sum(len(o['other']) for o in rec['opened'].values())
    procs += 1
    bad += bool(inside or other)
    h = rec['counts'].get('host', {})

    def total(prefix):
        return sum(n for k, n in h.items() if k.startswith(prefix))
    print('%s %s | inject %s | inside analysis: counted calls %d, foreign files %d, analysis calls %s | host: provider %d, '
          'truth entry %d, cache build %d, selection %d' % (
              p.parent.name, p.stem[6:], rec['inject'], inside, other,
              {k: v.get('analysis_calls') for k, v in sorted(scopes.items())}, total('provider:'), total('truth_entry:'),
              total('cache_build:'), total('selection:')))
print('processes', procs, '| with a counted call or foreign file inside the analysis', bad)

print('## E test 1 per run')
per = {}
for name, n, d in re.findall(r'^ok   (\S+) \| \S+: scalars (\d+), different (\d+)$', text(X / 't32/out/11_t1.txt'), re.M):
    c = per.setdefault(name, [0, 0, 0])
    c[0] += 1
    c[1] += int(n)
    c[2] += int(d)
for name, c in per.items():
    print(name, 'files %d scalars %d different %d' % tuple(c))
print('total', [sum(c[i] for c in per.values()) for i in range(3)])

print('## F harness')
new, old = json.loads(text(X / 'harness_32/STANDIN_EVIDENCE.json')), json.loads(text(R / 'exec/STANDIN_EVIDENCE_29.json'))
tot = [0, 0, 0, 0]
for c in old['classes']:
    a = set(old['classes'][c]['checks'])
    b = set(new['classes'].get(c, {'checks': {}})['checks'])
    row = [len(a), len(b), len(a - b), len(b - a)]
    tot = [x + y for x, y in zip(tot, row)]
    print('%s | dev29 %d | dev32 %d | not run %d | new %d %s' % ((c,) + tuple(row) + (sorted(b - a),)))
print('total | dev29 %d | dev32 %d | not run %d | new %d' % tuple(tot))
clean, stopped, other = [], [], []
for name, c in new['cohorts'].items():
    res = c.get('result', c)
    rcs = [v.get('rc') for v in (res.get('seeds') or {}).values()]
    if not rcs:
        other.append(name)
    elif all(x == 0 for x in rcs) and (res.get('joint') or {}).get('rc') == 0:
        clean.append(name)
    else:
        stopped.append('%s %s joint %s' % (name, rcs, (res.get('joint') or {}).get('rc')))
print('cohorts all rc 0', len(clean), clean)
print('cohorts with a built-in stop', len(stopped), stopped)
print('other', other)
print('not_run', new.get('not_run'), '| errors', new.get('errors'))

print('## G delivered earlier')
EXPECT = {'REPORT_CL436_SUPPLEMENT_04.md': '33e60b6a', 'REPORT_CL436_SUPPLEMENT_05.md': '710d5664',
          'REPORT_CL436_SUPPLEMENT_06.md': '30b620f1', 'REPORT_CL436_SUPPLEMENT_07.md': '38eddcf1',
          'SURVEY_PROJECTION_SIGN_MODULE.md': '05660da6', 'SURVEY_REVISION_NOTE.md': 'e1b6aa94',
          'FREEZE_CANDIDATE_CL436.md': '355ec5ac', 'CODE_SHA256SUMS.txt': 'f45bbac8', 'SUPP02_NOTES.md': '930735da',
          'exec/stage/dev29.tar': 'c38b1237', 'STOP_REPORT_CL436_SUPPLEMENT_10_C02.md': '472b61fd',
          'STOP_REPORT_CL436_SUPPLEMENT_10A_C02.md': 'a43faac8', 'STOP_REPORT_CL436_SUPPLEMENT_10B_BUILD.md': 'd46a7429',
          's10/records/C02_static_dev30.txt': 'b02b3ce8', 's10/records/C02_static_dev31.txt': '37aa6c2a',
          's10/stage/dev30.tar': '38d84eb4', 's10/stage/dev31.tar': 'a641b53b',
          's10/src/SPEC_WOMD_READER_v0_3_AMENDMENT_01_projection_sign.md': '79406ee0'}
bad = 0
for rel, pre in EXPECT.items():
    h = sha(R / rel)
    bad += not h.startswith(pre)
    print('same' if h.startswith(pre) else 'DIFFERENT', h, rel)
print('compared', len(EXPECT), '| different', bad)
n = bad2 = 0
for line in text(R / 'exec/stage/dev29.tar.sha256').splitlines()[1:]:
    p = R / 'code' / line[66:]
    if p.is_file():
        n += 1
        bad2 += sha(p) != line[:64]
print('code/ files that are dev29 members: compared', n, '| different', bad2)
