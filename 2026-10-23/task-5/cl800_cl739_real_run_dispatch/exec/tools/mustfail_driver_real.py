"""CL800 must-fail cases for check_driver_real.run, applied in memory to copies of the real config:
one more key changed (threads 4 -> 5); budgets left in; rehearsal left in; labels pointing at the rehearsal table;
stage0_expected_sha256 one digit changed; parallel 3; unlock key missing; plus the unmodified config (must pass).
usage: python -I -B mustfail_driver_real.py T5_ROOT REAL_JSON"""
import copy
import json
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import check_driver_real as K  # noqa: E402

sys.stdout.reconfigure(encoding='utf-8')
T5, rp = sys.argv[1:3]
base, s0 = K.load(T5)
real = json.load(open(rp, encoding='utf-8'))
bad = 0


def expect(name, cfg, should_fail):
    global bad
    print('--- case %s' % name)
    fails = K.run(base, cfg, s0)
    ok = bool(fails) == should_fail
    bad += not ok
    print('CASE %s observed=%s expected=%s %s' % (name, 'fail%s' % fails if fails else 'pass',
                                                  'fail' if should_fail else 'pass', 'PASS' if ok else 'FAIL'))


def mut(fn):
    c = copy.deepcopy(real)
    fn(c)
    return c


expect('baseline', real, False)
expect('threads_changed', mut(lambda c: c.update(threads=5)), True)
expect('budgets_left', mut(lambda c: c.update(budgets=base['budgets'])), True)
expect('rehearsal_left', mut(lambda c: c.update(rehearsal=base['rehearsal'])), True)
expect('labels_rehearsal_table', mut(lambda c: c.update(labels=base['labels'])), True)
expect('stage0_sha_one_digit', mut(lambda c: c.update(stage0_expected_sha256=c['stage0_expected_sha256'][:-1] +
                                                      ('0' if c['stage0_expected_sha256'][-1] != '0' else '1'))), True)
expect('parallel_3', mut(lambda c: c.update(parallel=3)), True)
expect('unlock_missing', mut(lambda c: c.pop('unlock')), True)
print('RESULT=%s' % ('PASS' if not bad else 'FAIL'))
sys.exit(1 if bad else 0)
