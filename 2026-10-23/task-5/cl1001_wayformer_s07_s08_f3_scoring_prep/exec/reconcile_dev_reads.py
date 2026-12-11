"""CL1001: reconcile the exploratory development reads (supplement 02 placebo x3, FDE x3) after collect_real_241.sh.
Checks the 241 log copy starts with the staged base, decodes the suffix, checks each new entry (CL1001 heading, own
purpose, reserved_before_open then closed, consecutive numbers), and appends the suffix to the PC log only if the PC
log still equals the base; otherwise STOP and keep both. Saves the collect stdout, the suffix and the SUMMARY files
(read from the collect stdout, digests checked against the sha256sum lines printed on 241) into
records/dev_reads_01/real/collected. New files only.
usage: python -B reconcile_dev_reads.py COLLECT_N"""
import base64
import hashlib
import json
import re
import sys
from pathlib import Path

TASK = Path(__file__).resolve().parents[1]
T5 = TASK.parent
SSH = T5 / 'cl131_post_seed2_tools/phase_b/ssh_log'
PC_LOG = T5 / 'cl149_seed2_usability_gate/DEV_TRUTH_ACCESS_LOG.md'
REAL = TASK / 'records/dev_reads_01/real'
PURPOSES = {'placebo_donor_ratio_exploratory', 'FDE exploratory, unregistered'}

n = sys.argv[1]
text = (SSH / f'{n}_10.4.42.241/stdout.txt').read_bytes().decode('utf-8')
base = (REAL / 'log.base.md').read_bytes()
out = REAL / 'collected'
out.mkdir()


def sha(b):
    return hashlib.sha256(b).hexdigest()


def new(name, data):
    with (out / name).open('xb') as f:
        f.write(data)
    print('WROTE', name, sha(data))


new(f'stdout_{n}.txt', text.encode('utf-8'))
checks = []
exp = re.search(r'^PREFIX_EXPECTED ([0-9a-f]{64})$', text, re.M).group(1)
got = re.search(r'^PREFIX_GOT ([0-9a-f]{64})$', text, re.M).group(1)
checks.append(('log_copy_prefix_equals_base', exp == got == sha(base), got))
suffix = base64.b64decode(re.search(r'^== SUFFIX_B64\n([A-Za-z0-9+/=]*)\n', text, re.M).group(1))
new('log.suffix', suffix)
s = suffix.decode('utf-8')
heads = re.findall(r'^## 第 (\d+) 条（CL1001，([^）]*)）$', s, re.M)
events = [json.loads(line) for line in s.splitlines() if line.startswith('{')]
first = max(map(int, re.findall(r'^#{1,6}\s*第\s*(\d+)\s*条', base.decode('utf-8'), re.M))) + 1
nums = [int(h[0]) for h in heads]
ok = (nums == list(range(first, first + len(nums))) and all(h[1] in PURPOSES for h in heads)
      and s.startswith('\n## 第') and len(events) == 2 * len(heads))
for i, (num, purpose) in enumerate(heads):
    ev = [e for e in events if e['number'] == int(num)]
    ok = ok and [e['event'] for e in ev] == ['reserved_before_open', 'closed'] and all(e['purpose'] == purpose for e in ev)
checks.append(('suffix_entries_well_formed', ok, [(int(a), b) for a, b in heads]))
for e in events:
    print('EVENT', json.dumps(e, sort_keys=True, ensure_ascii=False))

# SUMMARY / CHECK_SPLIT / ACCESS / READ_COUNTS bytes from the collect stdout, checked against the printed digests
for m in re.finditer(r'^== DIR (\S+)\n', text, re.M):
    d = m.group(1)
    tag = d.rstrip('/').split('/')[-2].replace('cl1001_', '') + '_' + d.rstrip('/').split('/')[-1]
    seg = text[m.end():].split('\n== DIR ', 1)[0]
    for j in ('CHECK_SPLIT.json', 'ACCESS.json', 'READ_COUNTS.json', 'SUMMARY.json'):
        mm = re.search(r'^-- ' + re.escape(j) + r'\n(.*?)\n([0-9a-f]{64})  ' + re.escape(d + '/' + j) + r'\n', seg, re.M | re.S)
        if not mm:
            continue
        body, printed = mm.group(1), mm.group(2)
        data = None
        for cand in (body.encode('utf-8'), (body + '\n').encode('utf-8')):
            if sha(cand) == printed:
                data = cand
        checks.append((f'bytes_{tag}_{j}', data is not None, printed))
        if data is not None:
            new(f'{tag}_{j}', data)

pc_now = PC_LOG.read_bytes()
all_ok = all(c[1] for c in checks)
if not all_ok:
    print('RESULT reconcile STOP: a check failed; PC log not changed')
elif pc_now != base:
    print('RESULT reconcile STOP: the PC log changed since the base; nothing appended, both copies kept')
    all_ok = False
else:
    with PC_LOG.open('ab') as f:
        f.write(suffix)
    after = PC_LOG.read_bytes()
    checks.append(('pc_log_equals_base_plus_suffix', after == base + suffix, sha(after)))
    print('RECONCILED pc_log', sha(after))
for name, ok_, info in checks:
    print('CHECK', name, 'PASS' if ok_ else 'FAIL', info if info is not None else '')
print('RESULT reconcile', 'PASS' if all(c[1] for c in checks) and all_ok else 'FAIL')
