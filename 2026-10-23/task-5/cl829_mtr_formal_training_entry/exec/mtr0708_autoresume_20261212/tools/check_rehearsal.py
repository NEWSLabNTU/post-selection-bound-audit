"""Judge the stand-in rehearsal of the auto-resume program (runs on the PC on the returned CASE lines).
usage: python -B check_rehearsal.py OUTPUT.txt [--selftest]
The expected rows are the acceptance plan (ACCEPTANCE_PLAN_20261212.md); the selftest changes one field per row and each must then FAIL."""
import copy
import json
import sys

OK = dict(outcome='TRAINED', reason=None)
NO = dict(outcome='REPORT', attempts_started=[])
WANT = {
    # must pass
    'timeout_once': dict(OK, attempts_started=['a0003'], causes=['cuda_launch_timeout'], origin_epochs=[3], verified=1, binding_equal=[True], chain_epochs=[[1, 2, 3]],
                         entry_files_changed=[['mtr_runtime.py']], record_events=['stop_cause_before_resume', 'resume_submitted', 'resume_first_step']),
    'timeout_advance_oom': dict(OK, attempts_started=['a0003', 'a0004', 'a0005'], causes=['cuda_launch_timeout', 'cuda_launch_timeout', 'first_batch_out_of_memory'],
                                origin_epochs=[3, 4, 4], verified=2, binding_equal=[True, True, True], chain_epochs=[[1, 2, 3], [1, 2, 3, 4], [1, 2, 3, 4]],
                                submitted_after_card_freed=['a0005']),
    # must refuse: the four of the supplement
    'other_cause_ecc': dict(NO, reason='other_cause'),
    'other_cause_nas': dict(NO, reason='other_cause'),
    'other_cause_oom_mid_epoch': dict(NO, reason='other_cause'),
    'other_cause_killed': dict(NO, reason='other_cause'),
    'process_alive': dict(NO, reason='seed_process_alive'),
    'limit_used': dict(outcome='REPORT', reason='resume_limit_reached', attempts_started=['a0003', 'a0004', 'a0005'], origin_epochs=[3, 3, 3]),
    'not_archived_no_event': dict(NO, reason='last_checkpoint_not_archived'),
    'not_archived_bytes': dict(NO, reason='last_checkpoint_not_archived'),
    'not_archived_newer_file': dict(NO, reason='last_checkpoint_not_archived'),
    # must refuse: further rows
    'no_checkpoint': dict(NO, reason='no_checkpoint'),
    'next_exists': dict(NO, reason='next_attempt_already_exists'),
    'no_release': dict(outcome=None, attempts_started=[], rc=1),
    'second_watcher': dict(outcome='STOPPED_BY_FILE', attempts_started=[], second={'rc': 1, 'said': 'REFUSED: another watcher of this seed holds the lock'}),
}


def judge(got):
    bad = ['%s missing' % n for n in WANT if n not in got]
    for n, want in WANT.items():
        for k, x in want.items():
            if n in got and got[n].get(k) != x:
                bad.append('%s: %s is %r, want %r' % (n, k, got[n].get(k), x))
    return bad


def main():
    text = open(sys.argv[1], encoding='utf-8', errors='replace').read()
    got = {}
    for line in text.splitlines():
        if line.startswith('CASE '):
            d = json.loads(line[5:])
            got[d['case']] = d
    bad = judge(got)
    for n in WANT:
        d = got.get(n, {})
        print('%-5s %-26s %s / %s started %s (%s s)' % ('FAIL' if any(b.startswith(n + ':') or b == n + ' missing' for b in bad) else 'PASS', n, d.get('outcome'), d.get('reason'), d.get('attempts_started'), d.get('seconds')))
    done = 'REHEARSAL_DONE %d' % len(WANT) in text
    print('RESULT: %s (%d rows, finished line %s)' % ('PASS' if not bad and done else 'FAIL', len(WANT), done))
    for b in bad:
        print('  ' + b)
    if '--selftest' in sys.argv:
        caught = 0
        for n, want in WANT.items():
            g = copy.deepcopy(got)
            k = 'reason' if want.get('reason') else 'attempts_started' if want.get('attempts_started') else 'outcome'
            g[n][k] = 'changed'
            caught += any(b.startswith(n + ': ' + k) for b in judge(g))
        print('SELFTEST: %d/%d single-field changes caught' % (caught, len(WANT)))
        return 0 if caught == len(WANT) and not bad and done else 1
    return 0 if not bad and done else 1


if __name__ == '__main__':
    sys.exit(main())
