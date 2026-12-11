#!/usr/bin/env python3
"""CL447: tests of relay_cases_v1.py on synthetic logs, run before watch v6 is started.  argv: <relay_cases_v1.py>"""
import importlib.util
import sys

sys.dont_write_bytecode = True
spec = importlib.util.spec_from_file_location('r', sys.argv[1])
R = importlib.util.module_from_spec(spec)
spec.loader.exec_module(R)
bad = 0


def expect(name, got, want):
    global bad
    bad += got != want
    print('%-66s %s' % (name, 'OK' if got == want else 'BAD got=%r want=%r' % (got, want)))


def hits(log, progress, now):
    return [' '.join(h.split()[:2]) for h in R.cases(log, progress, R.when(now))[1]]


P = lambda b, t, s='PASS': {'batch': 'train-s02-batch-' + b, 'status': s, 't': '2026-11-22T%s+0800' % t}
HEAD = '--- tick 2026-11-22T05:00:00+08:00\npassed batches: 0; done: 1\n'
OK = 'chunk 0/2 ok raw=1073741824 c=100 10.00s\n'
SLOW = 'chunk 0/2 ok raw=1073741824 c=100 999.99s\n'
V = lambda b, sfx='': '=== train-s02-batch-%s-wayformer-full%s verified 2026-11-22T11:00:00+08:00\n' % (b, sfx)
base = [P('0001', '04:00:00'), P('0005', '10:00:00')]

expect('not verified, 1 h 59 min', hits(HEAD, base, '2026-11-22T11:59:00+08:00'), [])
expect('not verified, exactly 2 h', hits(HEAD, base, '2026-11-22T12:00:00+08:00'), [])
expect('not verified, over 2 h', hits(HEAD, base, '2026-11-22T12:00:01+08:00'), ['NO_VERIFIED_AFTER_2H 0005'])
expect('verified', hits(HEAD + OK + V('0005'), base, '2026-11-22T15:00:00+08:00'), [])
expect('verified under an attempt suffix', hits(HEAD + V('0005', '-a3'), base, '2026-11-22T15:00:00+08:00'), [])
expect('started, not verified, over 2 h',
       hits(HEAD + '=== train-s02-batch-0005-wayformer-full start 2026-11-22T10:10:00+08:00\n' + OK, base,
            '2026-11-22T13:00:00+08:00'), ['NO_VERIFIED_AFTER_2H 0005'])
expect('very slow but ok chunks, inside 2 h: no report', hits(HEAD + SLOW * 5, base, '2026-11-22T11:00:00+08:00'), [])
expect('another batch verified does not count', hits(HEAD + V('0006'), base, '2026-11-22T15:00:00+08:00'),
       ['NO_VERIFIED_AFTER_2H 0005'])
expect('failed chunk', hits(HEAD + 'chunk 3 attempt 1 FAILED rc=1 0 src=a dst=b secs\n' + V('0005'), base,
                            '2026-11-22T11:00:00+08:00'), ['CHUNK_NOT_OK line=3'])
expect('failed chunk that later succeeded is still reported',
       hits(HEAD + 'chunk 3 attempt 1 FAILED rc=1\n' + OK, base, '2026-11-22T11:00:00+08:00'), ['CHUNK_NOT_OK line=3'])
expect('giving up', hits(HEAD + 'GIVING UP at chunk 3\n', base, '2026-11-22T11:00:00+08:00'), ['CHUNK_NOT_OK line=3'])
expect('line still being written', hits(HEAD + 'chunk 4/50 ok raw=10737', base, '2026-11-22T11:00:00+08:00'), [])
expect('CRLF log', hits((HEAD + OK + V('0005')).replace('\n', '\r\n'), base, '2026-11-22T15:00:00+08:00'), [])
expect('failed attempt only: nothing expected', hits(HEAD, base[:1] + [P('0005', '10:00:00', 'FAILED')],
                                                     '2026-11-22T15:00:00+08:00'), [])
expect('gate line ignored', hits(HEAD, base[:1] + [{'batch': 'gate-train-s02-batch-0001', 'status': 'PASS',
                                                    't': '2026-11-22T10:00:00+0800'}], '2026-11-22T15:00:00+08:00'), [])
expect('before-log count differs from "done": hits',
       hits(HEAD, [P('0001', '04:00:00'), P('0002', '04:30:00')], '2026-11-22T09:00:00+08:00'),
       ['NO_VERIFIED_AFTER_2H 0001', 'NO_VERIFIED_AFTER_2H 0002'])
expect('before-log batch with a start line: hit',
       hits(HEAD + '=== train-s02-batch-0001-wayformer-full start 2026-11-22T05:10:00+08:00\n', base[:1],
            '2026-11-22T09:00:00+08:00'), ['NO_VERIFIED_AFTER_2H 0001'])
expect('empty log: every old batch is a hit', hits('', base[:1], '2026-11-22T09:00:00+08:00'), ['NO_VERIFIED_AFTER_2H 0001'])
expect('before-log batch is printed every poll',
       any(x.startswith('OUTSIDE_LOG 0001') for x in R.cases(HEAD, base, R.when('2026-11-22T11:00:00+08:00'))[0]), True)
print('failed', bad)
sys.exit(1 if bad else 0)
