"""PC, research 11, 2026-12-24.  Tests the judge of wait241_t1_01.py on the real 19:46 look (formal_look3_w1224_01.txt)
and on single-change copies of it, written to t1w_test/ beside this script.  No ssh.
usage: python -I -B test_wait241_t1_01.py"""
import importlib.util
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
spec = importlib.util.spec_from_file_location('w', HERE / 'wait241_t1_01.py')
w = importlib.util.module_from_spec(spec)
spec.loader.exec_module(w)
base = (HERE / 'formal_look3_w1224_01.txt').read_text(encoding='utf-8')
out = HERE / 't1w_test'
out.mkdir(exist_ok=True)
ANCHOR = '  2026-12-24 19:40:05 COUNT policy_fit'


def add(line):
    assert base.count(ANCHOR) == 1
    return base.replace(ANCHOR, line + '\n' + ANCHOR)


def swap(old, new):
    assert base.count(old) == 1, old
    return base.replace(old, new)


CASES = [
    ('real_1946', base, 'CONTINUE'),
    ('child_gone', swap('CHILD 3933856 allowed=8,11,15-18,21-22 threads=9 rss_kib=13847196 vmhwm_kib=16523268',
                        'CHILD none'), 'PROCESS_GONE'),
    ('result_fault', add('  2026-12-24 20:00:00 result seed=- fit=- seconds=- policy=- steps=- status=fault'),
     'STOP_OR_ERROR'),
    ('threads_failed', add('  2026-12-24 20:00:00 threads_reset_failed seed=20261006 fit=- seconds=- policy=- steps=- '
                           'status=-'), 'STOP_OR_ERROR'),
    ('unknown_stage', add('  2026-12-24 20:00:00 UNKNOWN_STAGE oddity seed=-'), 'STOP_OR_ERROR'),
    ('exit_present', swap('19:46:53 EXIT none', '19:46:53 EXIT {"rc": 1}'), 'STOP_OR_ERROR'),
    ('journal_odd', swap('  JOURNAL 2026-12-24 16:34:31 reserve-20261006.done',
                         '  JOURNAL 2026-12-24 16:34:31 reserve-20261006.done\n  JOURNAL 2026-12-24 20:00:00 fault'),
     'STOP_OR_ERROR'),
    ('child_txt_grew', swap('CHILD_TXT_BYTES 5169', 'CHILD_TXT_BYTES 6020'), 'STOP_OR_ERROR'),
    ('seed1_scored', add('  2026-12-24 21:40:00 seed_scored seed=20261006 fit=- seconds=18329.0 policy=- steps=- '
                         'status=-'), 'SEED1_DONE'),
    ('seed1_written', add('  2026-12-24 21:40:00 seed_scored seed=20261006 fit=- seconds=18329.0 policy=- steps=- '
                          'status=-\n  2026-12-24 21:44:31 seed_written seed=20261006 fit=- seconds=- policy=- steps=- '
                          'status=-'), 'SEED1_DONE'),
    ('seed2_scored_only', add('  2026-12-24 21:40:00 seed_scored seed=20261007 fit=- seconds=1.0 policy=- steps=- '
                              'status=-'), 'CONTINUE'),
    ('no_end_marker', base.replace('LOOK3 end', 'LOOK3 cut'), 'UNREADABLE'),
    ('ssh_rc_255', base.replace('rc=0', 'rc=255'), 'UNREADABLE'),
]
bad = 0
for name, text, want in CASES:
    (out / (name + '.txt')).write_text(text, encoding='utf-8')
    got, info = w.judge(text)
    ok = got == want
    bad += not ok
    print('CASE', name, 'want', want, 'got', got, 'OK' if ok else 'MISMATCH')
    for x in info:
        if x.startswith('ESTIMATE') or name != 'real_1946' and x not in w.judge(base)[1]:
            print('    ', x)
print('RESULT', 'PASS' if bad == 0 else 'FAIL', 'cases', len(CASES), 'mismatches', bad)
sys.exit(1 if bad else 0)
