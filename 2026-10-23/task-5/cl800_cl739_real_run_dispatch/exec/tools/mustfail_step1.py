"""CL800 must-fail cases for compare_step1.run, applied in memory to the saved step-1 stdout:
header SHA one digit changed; two slice hashes swapped; one reference file SHA one digit changed; object_ids SHA one
digit changed; real_v13 exists; one s07_watchdog process; an MPS daemon; avail below the limit; one ITEM line missing;
plus the unmodified text (must pass).
usage: python -I -B mustfail_step1.py T5_ROOT SSH_STDOUT"""
import json
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import compare_step1 as C  # noqa: E402

sys.stdout.reconfigure(encoding='utf-8')
T5, so = sys.argv[1:3]
text = open(so, encoding='utf-8').read()
exp = C.expected(T5)
lines = text.splitlines()
bad = 0


def flip(h):
    return h[:-1] + ('0' if h[-1] != '0' else '1')


def sub(pred, fn):
    idx = [i for i, x in enumerate(lines) if pred(x)]
    assert len(idx) == 1, idx
    t = list(lines)
    t[idx[0]] = fn(t[idx[0]])
    return '\n'.join(t)


def expect(name, t, should_fail):
    global bad
    print('--- case %s' % name)
    fails = C.run(t, exp)
    ok = bool(fails) == should_fail
    bad += not ok
    print('CASE %s observed=%s expected=%s %s' % (name, 'fail%s' % fails if fails else 'pass',
                                                  'fail' if should_fail else 'pass', 'PASS' if ok else 'FAIL'))


expect('baseline', text, False)
expect('header_one_digit', sub(lambda x: x.startswith('ITEM1_header_sha '), lambda x: flip(x)), True)


def swap_slices(x):
    k, v = x.split(' ', 1)
    s = json.loads(v)
    return '%s %s' % (k, json.dumps([s[1], s[0]] + s[2:]))


expect('slices_swapped', sub(lambda x: x.startswith('ITEM1_slice_header_sha '), swap_slices), True)
expect('ref_file_one_digit', sub(lambda x: x.startswith('ITEM2 ') and x.endswith('report_P7.json'),
                                 lambda x: 'ITEM2 ' + flip(x.split()[1]) + '  report_P7.json'), True)
expect('object_ids_one_digit', sub(lambda x: x.startswith('ITEM3_object_ids '), flip), True)
expect('real_v13_exists', sub(lambda x: x.startswith('ITEM4_real_v13 '), lambda x: 'ITEM4_real_v13 exists'), True)
expect('one_watchdog_process', sub(lambda x: x.startswith('ITEM5_own_cl739_processes '),
                                   lambda x: 'ITEM5_own_cl739_processes 1'), True)
expect('mps_present', sub(lambda x: x.startswith('ITEM5_mps '), lambda x: 'ITEM5_mps 1'), True)
expect('avail_low', sub(lambda x: x.startswith('ITEM5_avail_bytes '), lambda x: 'ITEM5_avail_bytes %d' % (C.MIN_AVAIL - 1)), True)
expect('line_missing', '\n'.join(x for x in lines if not x.startswith('ITEM3_retention_gate ')), True)
print('RESULT=%s' % ('PASS' if not bad else 'FAIL'))
sys.exit(1 if bad else 0)
