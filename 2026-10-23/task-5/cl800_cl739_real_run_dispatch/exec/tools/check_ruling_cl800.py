"""CL800 step 0 for the ruling RULING_CL800_POLL_AND_START_r2.md (own check): ruling digest, its CLAIMS receipt, the
ruling's claims C01-C10 and the gate record's claims (GATE_CL801_CL800_STEPS_1_2_r2.md).  Observed vs expected;
exit 1 on any mismatch.
usage: python -I -B check_ruling_cl800.py T5_ROOT"""
import hashlib
import os
import sys

sys.stdout.reconfigure(encoding='utf-8')
T5 = sys.argv[1]
DD = os.path.join(T5, 'cl800_cl739_real_run_dispatch')
RULING_SHA = 'b1577e1e8e3057b7cdfc5fd2ce2ce159cb0bd924a0e761da233572e0e8ab0885'
bad = 0


def sha(p):
    return hashlib.sha256(open(p, 'rb').read()).hexdigest()


def tp(path):
    return os.path.join(T5, path.replace('T5\\', '', 1).replace('\\', os.sep))


def check(name, obs, exp):
    global bad
    ok = obs == exp
    bad += not ok
    print('CHECK %s observed=%s expected=%s %s' % (name, obs, exp, 'PASS' if ok else 'FAIL'))


def claims_of(path, prefix, n_expected):
    cl = [x for x in open(path, encoding='utf-8').read().split('```claims')[1].split('```')[0].strip().split('\n')]
    check('%s_n_claims' % prefix, len(cl), n_expected)
    for c in cl:
        parts = [s.strip() for s in c.split('|')]
        cid, kind = parts[0], parts[1]
        if kind in ('sha', 'exec'):
            check('%s_%s_%s' % (prefix, cid, kind), sha(tp(parts[2])), parts[3])
        else:
            n, sub = int(parts[3]), parts[4].split('contains', 1)[1].strip().strip('"')
            check('%s_%s_line%d' % (prefix, cid, n), sub in open(tp(parts[2]), encoding='utf-8').read().split('\n')[n - 1], True)


ruling = os.path.join(DD, 'RULING_CL800_POLL_AND_START_r2.md')
check('ruling_sha', sha(ruling), RULING_SHA)
rc = open(os.path.join(DD, 'CLAIMS_RULING_CL800_POLL_AND_START_r2.txt'), encoding='utf-8').read().strip().split('\n')
check('receipt_last_line', rc[-1].strip(), 'RESULT: PASS')
check('receipt_draft_sha', [x.split()[-1] for x in rc if x.startswith('draft sha256 after fill')], [RULING_SHA])
check('receipt_flags', [x.strip() for x in rc if x.startswith('flags:')], ['flags: 0'])
check('receipt_10_MATCH', sum(1 for x in rc if x.startswith('C') and x.rstrip().endswith('| MATCH')), 10)
claims_of(ruling, 'ruling', 10)
gate = os.path.join(DD, 'GATE_CL801_CL800_STEPS_1_2_r2.md')
grc = open(os.path.join(DD, 'CLAIMS_GATE_CL801_CL800_STEPS_1_2_r2.txt'), encoding='utf-8').read().strip().split('\n')
check('gate_receipt_last_line', grc[-1].strip(), 'RESULT: PASS')
check('gate_receipt_draft_sha', [x.split()[-1] for x in grc if x.startswith('draft sha256 after fill')], [sha(gate)])
claims_of(gate, 'gate', 15)
print('RESULT=%s' % ('PASS' if not bad else 'FAIL'))
sys.exit(1 if bad else 0)
