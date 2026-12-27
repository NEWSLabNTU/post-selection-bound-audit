"""PC, research 11, 2026-12-24.  Tests the judge of wait241_t1_02.py on the real 20:46 and 21:46 looks (t1w/) and on
single-change copies of the 21:46 look, written to t1w_test02/ beside this script.  No ssh.
usage: python -I -B test_wait241_t1_02.py"""
import importlib.util
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
spec = importlib.util.spec_from_file_location('w', HERE / 'wait241_t1_02.py')
w = importlib.util.module_from_spec(spec)
spec.loader.exec_module(w)
base = (HERE / 't1w/look_t1_1224214645.txt').read_text(encoding='utf-8')
early = (HERE / 't1w/look_t1_1224204637.txt').read_text(encoding='utf-8')
out = HERE / 't1w_test02'
out.mkdir(exist_ok=True)
ANCHOR = '  2026-12-24 21:25:44 COUNT policy_fit'
CHILD = 'CHILD 3933856 allowed=8,11,15-18,21-22 threads=9 rss_kib=13769332 vmhwm_kib=16555204'
J_LAST = '  JOURNAL 2026-12-24 21:26:02 reserve-20261007.done'
RESULT_OK = '  2026-12-25 07:10:00 result seed=- fit=- seconds=- policy=- steps=- status=complete'


def swap(text, old, new):
    assert text.count(old) == 1, old
    return text.replace(old, new)


def add(line, text=None):
    return swap(text or base, ANCHOR, line + '\n' + ANCHOR)


ended = swap(swap(add(RESULT_OK), CHILD, 'CHILD none'), '21:46:49 EXIT none', '21:46:49 EXIT {"rc": 0}')
CASES = [
    ('real_2146', base, 'CONTINUE'),
    ('real_2046', early, 'CONTINUE'),
    ('child_gone', swap(base, CHILD, 'CHILD none'), 'PROCESS_GONE'),
    ('gone_with_exit_no_result', swap(swap(base, CHILD, 'CHILD none'), '21:46:49 EXIT none', '21:46:49 EXIT {"rc": 1}'),
     'PROCESS_GONE'),
    ('result_complete_alive', add(RESULT_OK), 'RUN_ENDED'),
    ('result_complete_ended', ended, 'RUN_ENDED'),
    ('result_fault', add(RESULT_OK.replace('status=complete', 'status=fault')), 'STOP_OR_ERROR'),
    ('result_complete_child_txt_grew', swap(add(RESULT_OK), 'CHILD_TXT_BYTES 5169', 'CHILD_TXT_BYTES 7000'),
     'STOP_OR_ERROR'),
    ('threads_failed', add('  2026-12-24 22:00:00 threads_reset_failed seed=20261007 fit=- seconds=- policy=- steps=- '
                           'status=-'), 'STOP_OR_ERROR'),
    ('unknown_stage', add('  2026-12-24 22:00:00 UNKNOWN_STAGE oddity seed=-'), 'STOP_OR_ERROR'),
    ('exit_present_alive', swap(base, '21:46:49 EXIT none', '21:46:49 EXIT {"rc": 0}'), 'STOP_OR_ERROR'),
    ('journal_odd', swap(base, J_LAST, J_LAST + '\n  JOURNAL 2026-12-25 01:00:00 fault'), 'STOP_OR_ERROR'),
    ('journal_end_names', swap(base, J_LAST, J_LAST + '\n  JOURNAL 2026-12-25 07:00:00 primary\n  JOURNAL 2026-12-25 '
                               '07:00:00 primary.done\n  JOURNAL 2026-12-25 07:00:01 supplement.done'), 'CONTINUE'),
    ('child_txt_grew', swap(base, 'CHILD_TXT_BYTES 5169', 'CHILD_TXT_BYTES 6020'), 'STOP_OR_ERROR'),
    ('no_end_marker', base.replace('LOOK3 end', 'LOOK3 cut'), 'UNREADABLE'),
    ('ssh_rc_255', base.replace('rc=0', 'rc=255'), 'UNREADABLE'),
]
bad = 0
ref = set(w.judge(base)[1])
for name, text, want in CASES:
    (out / (name + '.txt')).write_text(text, encoding='utf-8')
    got, info = w.judge(text)
    ok = got == want
    bad += not ok
    print('CASE', name, 'want', want, 'got', got, 'OK' if ok else 'MISMATCH')
    for x in info:
        if name == 'real_2146' or x not in ref:
            print('    ', x[:200])
print('RESULT', 'PASS' if bad == 0 else 'FAIL', 'cases', len(CASES), 'mismatches', bad)
sys.exit(1 if bad else 0)
