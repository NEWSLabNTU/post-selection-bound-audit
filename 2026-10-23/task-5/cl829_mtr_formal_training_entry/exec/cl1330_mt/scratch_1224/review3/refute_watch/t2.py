"""finish(): when are the ledgers opened once more. A stub seed; no record, no file."""
import sys
from types import SimpleNamespace as NS
F = 'D:/Codex/2026-10-23/task-5/cl829_mtr_formal_training_entry/exec/cl1330_mt/first_read_final'
sys.path.insert(0, F + '/code')
import staged_r11 as st
st.main.independent.compare_indices = lambda draws, n: None
GOOD, BAD = dict(status='complete', failure=None), dict(status='failed', failure=dict(category='unexpected_OSError'))


def case(name, receipts, docs, stored):
    asked = []

    def ledger(arm):
        asked.append(arm)
        return
        yield
    out = NS(seed=1, receipts=dict(receipts), unrecorded={}, stored=dict(stored), item12=None, index='x', **docs)
    out.held = NS(ids=(), origin=(), rows='old', beside_F='old', core=None, seen=dict(F=[], C=[]), speeds=[], z=NS(gate=dict(**{'pass': False})), truth=[], scored=None)
    st.Rows = lambda core: 'new'
    st.certificate_rows = lambda rows: 'new C'
    st.keep = lambda o, private, arm, build: o.receipts.__setitem__(arm, 'again') or True
    st.analyses = lambda *a: None
    print(name, '| open before', st.unfinished(out), end=' ')
    st.finish(out, None, None, ledger('F'), ledger('C'))
    print('| ledgers opened once more:', asked or 'none', '| open after', st.unfinished(out))


full = {k: 'd' for k in ('F', 'C', 'F_product', 'F_statistics', 'F_acted', 'F_decision', 'F_projection', 'F_profile', 'F_endpoint', 'C_product', 'C_profile')}
docs = dict(projection=GOOD, profile=GOOD, endpoint=GOOD, profile_C=GOOD)
kept = {k: GOOD for k in st.WHERE}
less = lambda *k: {a: b for a, b in full.items() if a not in k}
case('F_product not written ', less('F_product'), docs, kept)
case('F_statistics, C_product', less('F_statistics', 'C_product'), docs, kept)
case('F_endpoint made, not written', less('F_endpoint'), docs, {k: v for k, v in kept.items() if k != 'F_endpoint'})
case('F_endpoint itself failed', full, dict(docs, endpoint=BAD), dict(kept, F_endpoint=BAD))
case('C_profile itself failed', full, dict(docs, profile_C=BAD), dict(kept, C_profile=BAD))
