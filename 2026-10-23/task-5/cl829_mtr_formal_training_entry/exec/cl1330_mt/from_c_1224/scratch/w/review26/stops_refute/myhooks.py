"""Faults of this review, on top of hooks41 of the package. args['own'][<step>] = list of
  flip_between     one bit of one coordinate of the truth in memory turns after F was streamed and sealed, before the second fit reads it (once, in stage 1)
  flip_at:<n>      the same bit turns when stage n begins to read the truth
  fit:<n>          the statistics of stage n raise after its F was streamed
  C:<n>            C of stage n breaks off at window 10
  ends:<n>         the endpoint collection of stage n raises once, at window 10
  decision:<n>     F_decision of stage n cannot be written under any name
  die_state:<k>    the process is gone when the k-th STATE would be written
  die_wait:<k>     gone while it waits for the k-th answer
"""
import importlib.util
import json
import os
import struct
import sys
from pathlib import Path


def turn(y):
    v = y[3][7, 0]
    w = struct.unpack('<d', struct.pack('<Q', struct.unpack('<Q', struct.pack('<d', v))[0] ^ (1 << 40)))[0]
    y[3][7, 0] = w
    return v, w


def files(doc, step):
    a = doc['rehearsal']['args']
    spec = importlib.util.spec_from_file_location('hooks41', a['hooks41'])
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    out = m.files(doc, step)
    own = [x.split(':') for x in a['own'].get(step, [])]
    if not own:
        return out
    import common41, endpoint40, ledger41, staged_r11 as staged, store41
    main, stages, note = sys.modules['__main__'], [0], Path(a['note']).with_name('own.jsonl')
    tell = lambda **k: note.open('a').write(json.dumps(dict(k, stage=stages[0])) + '\n')
    stage0 = staged.seed_stage

    def counted(*x, **k):
        stages[0] += 1
        return stage0(*x, **k)
    staged.seed_stage = counted
    for name, *p in own:
        n = int(p[0]) if p else 1
        if name == 'flip_between':
            view, done = common41.second_view, []

            def second_view(src, seed, y, view=view, done=done):
                if not done:
                    done.append(1)
                    v, w = turn(y)
                    tell(flip='between F and the second fit', moved_mm=abs(v - w) * 1000)
                yield from view(src, seed, y)
            common41.second_view = second_view
        elif name == 'flip_at':
            take = main.Truth.take

            def again(self, take=take, n=n):
                y = take(self)
                if stages[0] == n:
                    v, w = turn(y)
                    tell(flip='before stage %d' % n, moved_mm=abs(v - w) * 1000)
                return y
            main.Truth.take = again
        elif name == 'fit':
            one = staged.three.one

            def late(core, model, seed, ids, origin, cuts, table, draws, stream, *rest, one=one, n=n):
                if stages[0] == n:
                    for _ in stream:
                        pass
                    raise MemoryError('made-up')
                return one(core, model, seed, ids, origin, cuts, table, draws, stream, *rest)
            staged.three.one = late
        elif name == 'C':
            cert = ledger41.Source.certificate

            def certificate(self, *x, cert=cert, n=n, **k):
                for i, r in enumerate(cert(self, *x, **k)):
                    if i == 10 and stages[0] == n:
                        raise OSError('made-up')
                    yield r
            ledger41.Source.certificate = certificate
        elif name == 'ends':
            right, calls = endpoint40.window, []

            def window(*x, right=right, calls=calls, n=n):
                if stages[0] == n:
                    calls.append(1)
                    if len(calls) == 10:
                        raise MemoryError('made-up')
                return right(*x)
            endpoint40.window = window
        elif name == 'decision':
            begin = store41.Sink.begin_exclusive

            def begin_exclusive(self, seed, arm, begin=begin, n=n):
                if stages[0] == n and arm.startswith('F_decision'):
                    raise OSError(28, 'made-up')
                return begin(self, seed, arm)
            store41.Sink.begin_exclusive = begin_exclusive
        elif name == 'die_state':
            whole, left = common41.whole, [n]

            def write(path, data, whole=whole, left=left):
                if Path(path).name.startswith('STATE'):
                    left[0] -= 1
                    if not left[0]:
                        os._exit(9)
                return whole(path, data)
            common41.whole = write
        elif name == 'die_wait':
            import time
            kind = main.Seed
            wait, sleep = kind.wait, time.sleep

            def waits(self, *x, wait=wait, sleep=sleep, n=n, **k):
                time.sleep = (lambda s: os._exit(9)) if self.holds + 1 == n else sleep
                return wait(self, *x, **k)
            kind.wait = waits
    return out
