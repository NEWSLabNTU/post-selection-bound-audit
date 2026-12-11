"""CL720 r2: re-check every claim of PACKET_ZERO_LEVEL_SEEDS_r2.md's claims block on this machine (the receipt was made by the
reviewing session elsewhere), plus two facts the r2 text states about its sources:
  - kinds: sha (digest), ruling/line (the cited line contains the text), output (regex occurs exactly N times in the file);
  - F1: REPORT_CL231.md line 1536's selection table lists G_direct, P_del, H_cv, G_rank with 18 rows each
        (3 systems x (5 outer folds + final)), the text's "for every outer fold and final fit of each policy and system";
  - F2: the cost file's PLAN line for reviewer_cl709 is the only PLAN line with g_direct_sets=11.
The cost file is opened as allowed by DISPATCH_CL720_R2 section 3 (that one file only).
Prints observed and expected for every item.
usage: python -I -B check_packet_claims_cl720_r2.py <new output file>
"""
import collections
import hashlib
import pathlib
import re
import sys

sys.stdout.reconfigure(errors='backslashreplace')
T5 = pathlib.Path(r'D:\Codex\2026-10-23\task-5')
PACKET = T5/'cl720_planted_zero_seeds_consultation'/'PACKET_ZERO_LEVEL_SEEDS_r2.md'
PIN = 'e31dd951def828d88217918f76b4703eda73cb6ad2e77ea053e537da3260efbd'
out = pathlib.Path(sys.argv[1])
if out.exists():
    print('STOP: output exists')
    sys.exit(2)
assert hashlib.sha256(PACKET.read_bytes()).hexdigest() == PIN
lines, bad = [], []


def local(p):
    assert p.startswith('T5\\'), p
    return T5/p[3:].replace('\\', '/')


text = PACKET.read_text(encoding='utf-8')
for row in re.search(r'```claims\n(.*?)\n```', text, re.S).group(1).splitlines():
    parts = [p.strip() for p in row.split(' | ')]
    cid, kind, path = parts[0], parts[1], local(parts[2])
    if kind == 'sha':
        obs = hashlib.sha256(path.read_bytes()).hexdigest()
        ok = obs == parts[3]
        lines.append('%s sha | observed %s | expected %s | %s' % (cid, obs, parts[3], 'MATCH' if ok else 'DIFFERS'))
    elif kind in ('line', 'ruling'):
        n = int(parts[3])
        want = re.fullmatch(r'contains "(.*)"', parts[4]).group(1)
        src = path.read_text(encoding='utf-8').splitlines()[n - 1]
        ok = want in src
        lines.append('%s %s %s:%d | contains %r | observed %r | %s' % (cid, kind, parts[2], n, want, src[:140], 'MATCH' if ok else 'DIFFERS'))
    elif kind == 'output':
        pat = re.fullmatch(r'regex (.*)', parts[3]).group(1)
        want = int(re.fullmatch(r'exactly (\d+)', parts[4]).group(1))
        hits = re.findall(pat, path.read_text(encoding='utf-8'))
        ok = len(hits) == want
        lines.append('%s output %s | regex %r | observed %d | expected %d | %s' % (cid, parts[2], pat, len(hits), want, 'MATCH' if ok else 'DIFFERS'))
    else:
        ok = False
        lines.append('%s unknown kind %s | DIFFERS' % (cid, kind))
    bad += [] if ok else [cid]

rep = (T5/'cl231_policy_stage_real_run'/'REPORT_CL231.md').read_text(encoding='utf-8').splitlines()
assert 'outer_seed / final_seed' in rep[1535]
rows = []
for s in rep[1537:]:
    if not s.startswith('|'):
        break
    rows.append(s.split('|')[1].strip())
counts = dict(collections.Counter(rows))
want = {'G_direct': 18, 'G_rank': 18, 'H_cv': 18, 'P_del': 18}
ok = counts == want
bad += [] if ok else ['F1']
lines.append('F1 selection table after line 1536 (rows until the first non-table line) | observed %s | expected %s | %s'
             % (counts, want, 'MATCH' if ok else 'DIFFERS'))
cost = (T5/'cl709_planted_signal_answers_gate'/'cost_levels_cl709_run1.txt').read_text(encoding='utf-8').splitlines()
plan11 = [s.split()[1] for s in cost if s.startswith('PLAN ') and 'g_direct_sets=11 ' in s]
ok = plan11 == ['reviewer_cl709']
bad += [] if ok else ['F2']
lines.append('F2 PLAN lines with g_direct_sets=11 | observed %s | expected %s | %s' % (plan11, ['reviewer_cl709'], 'MATCH' if ok else 'DIFFERS'))
lines.append('items %d; not matching %s' % (len(lines), bad))
print('\n'.join(lines))
out.write_text('\n'.join(lines) + '\n', encoding='utf-8')
