"""Prints claim lines for the delivery: the one line of a named file that contains a given text. Reads named files only."""
import hashlib
import sys
from pathlib import Path

T5 = Path(__file__).resolve().parents[4]
F = 'cl829_mtr_formal_training_entry/exec/cl1330_mt/first_read_fields/'
K = 'cl1329_keyan11/da29/r2/collect_01/fit29/'
PLAN = ('cl858_handoff_wayformer_review_4/nuplan_142_short/posttraining_consult/executor_prep/'
        'MTR_REPLICATION_PLAN_SIGNATURE_CANDIDATE_v2.md')
A04 = 'cl428_womd_addendum04_freeze/WOMD_REGISTRATION_ADDENDUM_04_FROZEN.md'
Q = 'cl_mainline_mtr_scope_20261221/QUESTION.md'
NDP = 'cl1329_keyan11/ndp_s5_port/nl04/code/tree/cl436_womd_reader_implementation/k31_cl1027/cl1257_main/main.py'
WANT = [l.rstrip('\n').split('\t') for l in Path(sys.argv[1]).read_text('utf-8').splitlines() if l.strip()]
NAMES = dict(F=F, K=K, PLAN=PLAN, A04=A04, Q=Q, NDP=NDP)
bad = 0
for tag, kind, name, *needle in WANT:
    head, _, tail = name.partition(':')
    rel = (NAMES[head] + tail) if head in NAMES else name
    path = T5 / rel
    shown = 'T5\\' + rel.replace('/', '\\')
    if kind == 'sha' or kind == 'exec':
        print('%s | %s | %s | %s' % (tag, kind, shown, hashlib.sha256(path.read_bytes()).hexdigest()))
        continue
    rows = [i for i, l in enumerate(path.read_text('utf-8').splitlines(), 1) if needle[0] in l]
    if len(rows) != 1:
        bad += 1
        print('??', tag, rel, 'lines', rows[:8], '|', needle[0])
        continue
    print('%s | line | %s | %d | contains "%s"' % (tag, shown, rows[0], needle[0]))
print('unresolved', bad)
sys.exit(bool(bad))
