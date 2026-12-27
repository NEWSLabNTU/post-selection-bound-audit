"""CL1017-16 section 4 acceptance check of the server rehearsal, from the two collect records (n0_entry/records).
Usage: <python> -B check_reh_s16.py <collect118 record> <collect133 record> <out (new)>
Rows (ACCEPTANCE_PLAN_S16.md): A1 complete receipt -> exactly one launch, first progress, RATE_1H; A2 receipt digest one
char changed -> no handoff on 118 and no launch on 133; A3 lock exists -> no second launch; A4 free below threshold ->
no launch; X1 the real paths on 133 untouched by the rehearsal."""
import json, re, sys
from pathlib import Path


def sec(text, head):
    m = re.search(r'^=== %s\n(.*?)(?=^=== |\Z)' % re.escape(head), text, re.S | re.M)
    return m.group(1) if m else ''


t118 = Path(sys.argv[1]).read_text(encoding='utf-8', errors='replace')
t133 = Path(sys.argv[2]).read_text(encoding='utf-8', errors='replace')
rows = []


def row(name, good, detail=''):
    rows.append((good, f'{"PASS" if good else "FAIL"} {name} {detail}'.rstrip()))


h1, h2 = sec(t118, 'LOG H1'), sec(t118, 'LOG H2')
c1, c2, c3, c4 = (sec(t133, 'LOG C%d' % i) for i in (1, 2, 3, 4))
rate = sec(t133, 'RATE_1H C1').strip()
row('A1 118 H1 handed off', ' EXIT 0 HANDOFF_DONE' in h1 and 'NAS_H1 PRESENT' in t118)
row('A1 133 C1 one launch, first progress, RATE_1H written, done',
    all(k in c1 for k in (' LAUNCHED ', ' FIRST_PROGRESS ', ' RATE_1H_WRITTEN ', ' EXIT 0 DONE'))
    and re.search(r'^COUNT_C1 1$', t133, re.M) is not None and re.search(r'^LOCK_C1 PRESENT$', t133, re.M) is not None)
try:
    doc = json.loads(rate)
    row('A1 RATE_1H five fields', sorted(doc) == ['gpu_processes', 'ratio', 'rows_per_s', 'solo_rows_per_s', 'time'], str(sorted(doc)))
except ValueError as e:
    row('A1 RATE_1H five fields', False, repr(e))
row('A2 118 H2 refused, nothing on the NAS', ' EXIT 3 RECEIPT_BAD' in h2 and h2.count(' RECEIPT_CHECK_FAIL ') == 3 and 'NAS_H2 ABSENT' in t118)
row('A2 133 C2 refused: no lock, no launch', ' EXIT 3 HANDOFF_BAD' in c2 and 'checkpoint_sha256 equals weight digest' in c2
    and ' LOCK ' not in c2 and re.search(r'^COUNT_C2 ABSENT$', t133, re.M) is not None and re.search(r'^LOCK_C2 ABSENT$', t133, re.M) is not None)
row('A3 133 C3 lock exists: no second launch', ' EXIT 7 LOCK_EXISTS' in c3 and ' LAUNCHED ' not in c3
    and re.search(r'^COUNT_C1 1$', t133, re.M) is not None)
row('A4 133 C4 free below threshold: no launch', ' WAIT_FREE 4926 < 4927' in c4 and ' EXIT 6 CAP' in c4 and ' LOCK ' not in c4
    and re.search(r'^COUNT_C4 ABSENT$', t133, re.M) is not None and re.search(r'^LOCK_C4 ABSENT$', t133, re.M) is not None)
row('X1 real paths on 133 untouched', t133.count('REAL_ABSENT ') == 5 and 'REAL_PRESENT' not in t133)
rows.append((True, 'RESULT ' + ('PASS' if all(g for g, _ in rows) else 'FAIL')))
body = '\n'.join(x for _, x in rows) + '\n'
with open(sys.argv[3], 'x', encoding='utf-8', newline='\n') as f:
    f.write(body)
print(body, end='')
