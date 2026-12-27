"""My faults on top of hooks41. die_in_C: the process is gone at the tenth window of the C pass. die_after_product: gone when finish() starts the analyses again, F_product
just sealed there. die_before_note: gone when the first finish() has returned, before anything else."""
import importlib.util, os
from pathlib import Path

def files(doc, step):
    a = doc['rehearsal']['args']
    spec = importlib.util.spec_from_file_location('hooks41', a['hooks41'])
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    out = m.files(doc, step)
    mine = a['mine'].get(step, [])
    if 'die_in_C' in mine:
        import ledger41
        right = ledger41.Source.certificate
        def certificate(self, *x, **k):
            for i, y in enumerate(right(self, *x, **k)):
                if i == 10: os._exit(9)
                yield y
        ledger41.Source.certificate = certificate
    if 'die_after_product' in mine:
        import staged_r10
        right_a = staged_r10.analyses
        def analyses(o, *x):
            if staged_r10.kept(o.receipts, 'F_product') not in (None, 'F_product', 'F_product_2'): os._exit(9)
            return right_a(o, *x)
        staged_r10.analyses = analyses
    if 'die_before_note' in mine:
        import staged_r10
        right_f = staged_r10.finish
        def finish(*x, **k):
            right_f(*x, **k)
            os._exit(9)
        staged_r10.finish = finish
    return out
