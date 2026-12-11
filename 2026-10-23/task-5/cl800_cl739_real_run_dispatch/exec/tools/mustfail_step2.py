"""CL800 must-fail cases for compare_step2.run, applied in memory to the saved step-2 stdout:
one code file SHA one digit changed; one CODECHECK line FAILED; config SHA one digit changed; the unlock path absent;
budgets present; a STOP line; plus the unmodified text (must pass).
usage: python -I -B mustfail_step2.py T5_ROOT DRIVER_REAL_JSON SSH_STDOUT"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import compare_step2 as C  # noqa: E402

sys.stdout.reconfigure(encoding='utf-8')
T5, cfgp, so = sys.argv[1:4]
text = open(so, encoding='utf-8').read()
exp = C.expected(T5, cfgp)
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
expect('codefile_one_digit', sub(lambda x: x.startswith('CODEFILE ') and x.endswith('cl162/run_planted.py'),
                                 lambda x: 'CODEFILE ' + flip(x.split()[1]) + '  cl162/run_planted.py'), True)
expect('codecheck_failed', sub(lambda x: x == 'CODECHECK cl162/s07_watchdog.py: OK',
                               lambda x: 'CODECHECK cl162/s07_watchdog.py: FAILED'), True)
expect('config_sha_one_digit', sub(lambda x: x.startswith('CONFIG_sha '), flip), True)
expect('unlock_path_absent', sub(lambda x: x.startswith('CONFIG_path unlock '),
                                 lambda x: x.replace(' exists ', ' absent ', 1)), True)
expect('budgets_present', sub(lambda x: x.startswith('CONFIG_has_budgets '), lambda x: 'CONFIG_has_budgets True'), True)
expect('stop_line', text + '\nSTOP real_v13 exists', True)
print('RESULT=%s' % ('PASS' if not bad else 'FAIL'))
sys.exit(1 if bad else 0)
