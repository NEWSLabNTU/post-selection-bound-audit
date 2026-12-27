"""Three more deaths on top of hooks24 (read only); mine[<step>] names them.
  die_in_again        the process is gone at the tenth window of the second pass of C
  die_waiting:n       gone when it waits for the n-th answer, its HOLD on the disk
  die_at_state:n      gone when the n-th STATE would be written
  late                in the second stage F_profile cannot be written, under neither of its names
  second_fit          in the second stage the fit fails when its F is sealed"""
import importlib.util
import os
import sys
from pathlib import Path


def files(doc, step):
    a = doc['rehearsal']['args']
    spec = importlib.util.spec_from_file_location('hooks24', a['hooks24'])
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    out = m.files(doc, step)
    mine = {x.split(':')[0]: int((x.split(':') + ['1'])[1]) for x in a['mine'].get(step, [])}
    if 'die_in_again' in mine:
        import ledger41
        right, passes = ledger41.Source.certificate, []

        def certificate(self, *x, **k):
            passes.append(1)
            for i, y in enumerate(right(self, *x, **k)):
                if i == 10 and len(passes) == 2:
                    os._exit(9)
                yield y
        ledger41.Source.certificate = certificate
    if 'die_waiting' in mine:
        import time
        kind = sys.modules['__main__'].Seed
        wait, sleep = kind.wait, time.sleep

        def waits(self, *x, **k):
            time.sleep = (lambda s: os._exit(9)) if self.holds + 1 == mine['die_waiting'] else sleep
            return wait(self, *x, **k)
        kind.wait = waits
    if 'late' in mine:
        import store41
        begin, stages = store41.Sink.begin_exclusive, []

        def begin_exclusive(self, seed, arm):
            stages.extend([1] * (arm == 'F'))
            if len(stages) == 2 and arm.startswith('F_profile'):
                raise OSError('made-up')
            return begin(self, seed, arm)
        store41.Sink.begin_exclusive = begin_exclusive
    if 'second_fit' in mine:
        import staged_r11
        one, fits = staged_r11.three.one, []

        def late(core, model, seed, ids, origin, cuts, table, draws, stream, *rest):
            fits.append(1)
            if len(fits) == 2:
                for _ in stream:
                    pass
                raise MemoryError('made-up')
            return one(core, model, seed, ids, origin, cuts, table, draws, stream, *rest)
        staged_r11.three.one = late
    if 'die_at_state' in mine:
        import common41
        whole, left = common41.whole, [mine['die_at_state']]

        def write(path, data):
            if Path(path).name.startswith('STATE'):
                left[0] -= 1
                if not left[0]:
                    os._exit(9)
            return whole(path, data)
        common41.whole = write
    return out
