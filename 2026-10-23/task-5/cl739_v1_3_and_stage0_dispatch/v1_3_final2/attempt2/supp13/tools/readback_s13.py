"""CL739 supp 13 readback (own tool): every file listed in records/acceptance_plan_digest_s13.txt still has the recorded
SHA-256 after the runs; each run output ends in RESULT=PASS; prints the SHA-256 of the deliverables.
usage: python -I -B readback_s13.py SUPP13_DIR"""
import hashlib
import os
import sys

sys.stdout.reconfigure(encoding='utf-8')
S = sys.argv[1]
bad = 0


def sha(p):
    return hashlib.sha256(open(p, 'rb').read()).hexdigest()


for ln in open(os.path.join(S, 'records', 'acceptance_plan_digest_s13.txt'), encoding='utf-8'):
    if ln.startswith('recorded'):
        print(ln.strip())
        continue
    h, name = ln.strip().split(' *')
    ok = sha(os.path.join(S, name)) == h
    bad += not ok
    print('CHECK unchanged %s observed=%s expected=%s %s' % (name, sha(os.path.join(S, name))[:16], h[:16], 'PASS' if ok else 'FAIL'))
for out in ('check_s13_inputs_run1.out', 'check_lineref_table_run1.out', 'mustfail_lineref_run1.out',
            'scope_record_r3_run1.out', 'mustfail_scope_run1.out'):
    last = open(os.path.join(S, 'records', out), encoding='utf-8').read().strip().split('\n')[-1]
    ok = last == 'RESULT=PASS'
    bad += not ok
    print('CHECK result %s observed=%s expected=RESULT=PASS %s' % (out, last, 'PASS' if ok else 'FAIL'))
for p in ('../FREEZE_RECORD_v1_3_r3.md', 'records/lineref_table_r3.tsv', 'records/FREEZE_RECORD_v1_3_r3_vs_r2.diff',
          'records/make_record_r3_run1.out', 'records/check_lineref_table_run1.out', 'records/mustfail_lineref_run1.out',
          'records/scope_record_r3_run1.out', 'records/mustfail_scope_run1.out', 'records/scan_session_supp13.md',
          'STOP_SUPP13_CL739.md', 'ACCEPTANCE_PLAN_CL739_SUPP13.md'):
    print('SHA256 %s %s' % (sha(os.path.join(S, p)), p))
print('RESULT=%s' % ('PASS' if not bad else 'FAIL'))
sys.exit(1 if bad else 0)
