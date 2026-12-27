"""Deaths at chosen points on top of hooks41 (read only); mine[<step>] names them.
  die_in_C            the process is gone at the tenth window of the C pass
  die_after_product   gone when finish() starts the analyses again, F_product just sealed there
  die_after_finish:n  gone when the n-th finish() has returned, before anything else
  die_at_note         gone when the first state would be written
  die_at_handed       gone when the hand-over would be written, all states on disk
  memory              the first state write raises MemoryError
  spare_die:n         as die_after_finish, for a run with a spare disk"""
import importlib.util
import os
from pathlib import Path


def files(doc, step):
    a = doc['rehearsal']['args']
    spec = importlib.util.spec_from_file_location('hooks41', a['hooks41'])
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    out = m.files(doc, step)
    mine = {x.split(':')[0]: int((x.split(':') + ['1'])[1]) for x in a['mine'].get(step, [])}
    if mine:
        import common41
        import ledger41
        import staged_r11 as staged
    if 'die_in_C' in mine:
        right = ledger41.Source.certificate

        def certificate(self, *x, **k):
            for i, y in enumerate(right(self, *x, **k)):
                if i == 10:
                    os._exit(9)
                yield y
        ledger41.Source.certificate = certificate
    if 'die_after_product' in mine:
        analyses = staged.analyses

        def dies(o, *x):
            if staged.kept(o.receipts, 'F_product') not in (None, 'F_product', 'F_product_2'):
                os._exit(9)
            return analyses(o, *x)
        staged.analyses = dies
    if 'die_after_finish' in mine:
        finish, left = staged.finish, [mine['die_after_finish']]

        def ends(*x, **k):
            y = finish(*x, **k)
            left[0] -= 1
            if not left[0]:
                os._exit(9)
            return y
        staged.finish = ends
    if 'die_at_note' in mine or 'memory' in mine or 'die_at_handed' in mine:
        whole, hit = common41.whole, []

        def write(path, data):
            if Path(path).name.startswith('HANDED' if 'die_at_handed' in mine else 'STATE') and not hit:
                hit.append(1)
                if 'memory' in mine:
                    raise MemoryError()
                os._exit(9)
            return whole(path, data)
        common41.whole = write
    return out
