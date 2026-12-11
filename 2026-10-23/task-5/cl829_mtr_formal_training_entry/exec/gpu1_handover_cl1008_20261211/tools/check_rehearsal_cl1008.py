"""Check the CL1008 party A rehearsal output (saved ssh142 stdout.txt files) against the acceptance plan rows.
usage: python -B check_rehearsal_cl1008.py STDOUT_MAIN [STDOUT_R13]          -> PASS/FAIL per row, exit 1 on any FAIL
       python -B check_rehearsal_cl1008.py --selftest STDOUT_MAIN [STDOUT_R13] -> each row's single-field violation must FAIL
"""
import copy
import json
import re
import sys

CARD = 'GPU-548f003a-9a75-caeb-c967-b1b0a2eda7fe, 00000001:01:00.0, NVIDIA A100-PCIE-40GB, Disabled'


def parse(paths):
    cases, probe = {}, {}
    for p in paths:
        for line in open(p, encoding='utf-8', errors='replace'):
            line = line.rstrip('\n')
            if line.startswith('CASE_RESULT '):
                r = json.loads(line[len('CASE_RESULT '):])
                cases[r['case']] = r
            elif line.startswith('DRY_EVAL '):
                probe['dry'] = json.loads(line[len('DRY_EVAL '):])
            elif line.startswith('CARD_STDOUT '):
                probe['card_stdout'] = line[len('CARD_STDOUT ['):-1]
            elif line.startswith('CARD_RC '):
                probe['card_rc'] = int(line.split()[1])
    return cases, probe


def latency(r):
    if not r['call_unix'] or r['created_unix'] is None:
        return None
    return r['call_unix'][0] - r['created_unix']


def none_called_abandon(r):
    return r['waiter_rc'] == 0 and r['calls'] == 0 and r['outcomes'] == ['ABANDON_DEADLINE']


ROWS = [
    ('A-M1.1', 'R1_pass', 'all three conditions -> exactly one call, rc 0, CALLED',
     lambda r, p: r['waiter_rc'] == 0 and r['calls'] == 1 and r['outcomes'] == ['CALLED'] and r['launch_rc'] == [0],
     lambda r, p: r.update(calls=0)),
    ('A-M1.2', 'R2_no_end', 'no WF06 end record -> no call until deadline', lambda r, p: none_called_abandon(r),
     lambda r, p: r.update(calls=1)),
    ('A-M1.3', 'R3_gpu_busy', 'GPU1 has a compute process -> no call', lambda r, p: none_called_abandon(r),
     lambda r, p: r.update(calls=1)),
    ('A-M1.4', 'R4_readcheck', '08 read-check config present -> no call', lambda r, p: none_called_abandon(r),
     lambda r, p: r.update(calls=1)),
    ('A-M1.5', 'R10_gpu_query_fail', 'GPU query failure counts as not free -> no call', lambda r, p: none_called_abandon(r),
     lambda r, p: r.update(calls=1)),
    ('A-M2.1', 'R5_latency', 'real poll 15 s (not overridden); call <= 60 s after the end record appears',
     lambda r, p: r['calls'] == 1 and r['outcomes'] == ['CALLED'] and r['start_params'][0]['poll_s'] == 15.0
     and 'poll_s' not in r['start_params'][0]['overrides'] and latency(r) is not None and 0 <= latency(r) <= 60,
     lambda r, p: r.update(created_unix=r['call_unix'][0] - 70)),
    ('A-M2.2', 'R11_poll_too_long', 'poll interval above 20 s is refused before any call',
     lambda r, p: r['waiter_rc'] == 2 and r['calls'] == 0 and r['outcomes'] == ['BAD_PARAM'],
     lambda r, p: r.update(calls=1)),
    ('A-M3.1', 'R6_sha_mismatch', 'launch bytes with a different digest -> no call, LAUNCH_SHA_MISMATCH',
     lambda r, p: r['waiter_rc'] == 3 and r['calls'] == 0 and r['outcomes'] == ['LAUNCH_SHA_MISMATCH'],
     lambda r, p: r.update(calls=1)),
    ('A-M3.2', 'R1_pass', 'the launch script receives no arguments',
     lambda r, p: len(r['stdout_tail']) == 1 and 'args=[] exit=0' in r['stdout_tail'][0],
     lambda r, p: r.update(stdout_tail=['STANDIN_LAUNCH args=[x] exit=0'])),
    ('A-M3.3', 'R12_real_override', 'real mode refuses any non-default parameter (no stand-in path can be armed)',
     lambda r, p: r['waiter_rc'] == 2 and r['calls'] == 0 and r['stdout_first'].startswith('REFUSE real mode'),
     lambda r, p: r.update(waiter_rc=0)),
    ('A-M4.1', 'R7_deadline_past', 'started after the deadline -> no call, abandon record',
     lambda r, p: none_called_abandon(r) and 'CONDITIONS' not in r['events'],
     lambda r, p: r.update(calls=1)),
    ('A-M5.1', 'R8_second', 'second instance on the same state dir exits without START or call; log is a real file',
     lambda r, p: r['b_rc'] == 2 and r['events'].count('SECOND_INSTANCE_EXIT') == 1 and r['events'].count('START') == 1
     and r['calls'] == 0 and r['outcomes'] == ['ABANDON_DEADLINE'] and r['log_bytes'] > 0,
     lambda r, p: r.update(b_rc=0)),
    ('A-M5.2', 'R13_detached', 'started with setsid nohup in one ssh call, it calls after that call has ended',
     lambda r, p: r['calls'] == 1 and r['outcomes'] == ['CALLED'] and latency(r) is not None and 0 <= latency(r) <= 60
     and r.get('read_after_session') is True,
     lambda r, p: r.update(calls=0)),
    ('A-M6.1', 'R9_nonzero_rearm', 'nonzero launch -> one call, record, exit; re-armed instance refuses (ALREADY_CALLED)',
     lambda r, p: r['calls'] == 1 and r['launch_rc'] == [3] and r['outcomes'] == ['CALLED', 'ALREADY_CALLED']
     and r['waiter_rc'] == 0 and r['b_rc'] == 2,
     lambda r, p: r.update(calls=2)),
    ('A-X1', None, 'launch line 22 CARD string on 142 equals the expected value (stdout only), rc 0',
     lambda r, p: p.get('card_rc') == 0 and p.get('card_stdout') == CARD,
     lambda r, p: p.update(card_stdout=CARD.replace('Disabled', 'Enabled'))),
    ('A-X2', None, 'real-default dry evaluation runs with no override and sees the read-check config absent',
     lambda r, p: 'dry' in p and p['dry']['overrides'] == {} and p['dry']['conditions']['c3_readcheck_absent'] is True,
     lambda r, p: p['dry'].update(overrides={'poll_s': 2.0})),
]


def evaluate(cases, probe, rows=ROWS):
    out = []
    for rid, case, text, ok, _ in rows:
        r = cases.get(case) if case else {}
        if case and r is None:
            out.append((rid, case, text, False, 'case missing'))
            continue
        try:
            good = bool(ok(r, probe))
            note = ''
        except Exception as e:
            good, note = False, 'error %r' % (e,)
        if case == 'R5_latency' or case == 'R13_detached':
            note = (note + ' latency_s=%.3f' % latency(r)) if latency(r) is not None else note
        out.append((rid, case, text, good, note))
    return out


def main(argv):
    self_test = argv[:1] == ['--selftest']
    paths = argv[1:] if self_test else argv
    cases, probe = parse(paths)
    if 'R13_detached' in cases and len(paths) > 1:
        cases['R13_detached']['read_after_session'] = any('CASE_RESULT' in l and 'R13_detached' in l
                                                         for l in open(paths[1], encoding='utf-8', errors='replace'))
    if not self_test:
        res = evaluate(cases, probe)
        for rid, case, text, good, note in res:
            print('%s %-6s %-20s %s %s' % ('PASS' if good else 'FAIL', rid, case, text, note))
        bad = [x for x in res if not x[3]]
        print('RESULT %s rows=%d fail=%d' % ('PASS' if not bad else 'FAIL', len(res), len(bad)))
        return 1 if bad else 0
    caught = 0
    for i, row in enumerate(ROWS):
        c2, p2 = copy.deepcopy(cases), copy.deepcopy(probe)
        rid, case, text, ok, mutate = row
        mutate(c2.get(case, {}) if case else {}, p2)
        good = evaluate(c2, p2, [row])[0][3]
        print('%s %s single-field violation %s' % ('CAUGHT' if not good else 'MISSED', rid, 'judged FAIL' if not good else 'judged PASS'))
        caught += (not good)
    print('SELFTEST %s caught=%d of %d' % ('PASS' if caught == len(ROWS) else 'FAIL', caught, len(ROWS)))
    return 0 if caught == len(ROWS) else 1


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
