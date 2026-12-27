"""My faults on top of hooks23.py; extra[<step>] names them.
  cert_rows_once   certificate_rows() raises MemoryError the first time: the stage fails with its F records sealed
  die_in_stage2    after that, the process is gone at the tenth row of the F journal of the second stage"""
import importlib.util
import os


def files(doc, step):
    a = doc['rehearsal']['args']
    spec = importlib.util.spec_from_file_location('hooks23', a['hooks23'])
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    out = m.files(doc, step)
    extra = a['extra'].get(step, [])
    if extra:
        import staged_r10 as staged
        right, hit, row = staged.certificate_rows, [], staged.Journal.row

        def once(rows):
            if not hit:
                hit.append(1)
                raise MemoryError()
            return right(rows)
        staged.certificate_rows = once

        def dies(self, *x, **k):
            if hit and self.n == 10 and 'die_in_stage2' in extra:
                os._exit(9)
            return row(self, *x, **k)
        staged.Journal.row = dies
    return out
