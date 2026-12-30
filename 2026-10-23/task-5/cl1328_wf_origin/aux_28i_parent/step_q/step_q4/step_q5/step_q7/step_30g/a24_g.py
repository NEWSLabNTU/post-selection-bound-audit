"""30G A24 registered loans. Use only in the already approved statistics process.
The F and J keepers independently bind Cells to observed rows. This code selects
a previously registered capability, never creates evidence from a request.
"""
from threading import Lock


class Registered:
    """One transaction. No file paths, issuer, repeat, fallback or second stream."""

    def __init__(self, expected, inventory, *, f_at, j_at):
        import wf_cells_q5 as port
        q = port.q
        q.need(type(expected) is q.m.entry29l.Header and expected.model == 'Wayformer'
               and type(inventory) is q.Held and inventory.physical is None
               and callable(f_at) and callable(j_at) and f_at is not j_at, 'registration')
        self._lock = Lock()
        self._binding = port, expected, inventory, f_at, j_at

    def receive(self):
        with self._lock:
            binding, self._binding = self._binding, None
        if binding is None:
            raise ValueError('spent')
        port, expected, inventory, f_at, j_at = binding
        need = port.q.need
        # The port consumes one F before its J. Both observations must carry
        # their own source, row, key, menu and count. Never alias i and j.
        pending = None
        active = True
        used = set()

        def lookup(seed, path):
            nonlocal pending
            need(active and type(path) is tuple and len(path) == 3 and
                 type(path[1]) is int and path[1] >= 0 and seed in port.q.SEEDS,
                 'address')
            address = seed, path
            need(address not in used, 'duplicate')
            used.add(address)
            if path[0] == 'windows' and path[2] == 'actions':
                need(pending is None, 'unfinished-F')
                row = f_at(seed, path[1])
                need(type(row) is port.Cells and row.member is not None, 'F-registration')
                pending = seed, row.key, row.menu_ref, row.count
            else:
                need(type(path[0]) is type(path[2]) is int and (path[0],path[2]) == (9,2)
                     and pending is not None and pending[0] == seed, 'single-J')
                row = j_at(seed, path[1])
                need(type(row) is port.Cells and row.member is None and
                     port.q.same(pending,(seed,row.key,row.menu_ref,row.count)), 'J-registration')
                pending = None
            need(port.q.same((row.seed,row.path),address) and callable(row.at), 'observed-row')
            # _Loan._reader verifies the independent source digest and complete
            # expected row metadata before at() is invoked for even one scalar.
            return row

        try:
            result = port.wayformer(expected,inventory,lookup)
            need(pending is None, 'unpaired')
            return result
        finally:
            active = False
            used.clear()
