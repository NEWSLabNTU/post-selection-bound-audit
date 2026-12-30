"""Pure synthetic T3 port. No loading, signing, random draws or scoring."""
from typing import NamedTuple
import ad2_join as ad
import index10 as ix


class Scope(NamedTuple):
    target: str
    release: str
    access: str
    # A separately supplied, complete ordered toy comparison reference.
    windows: tuple
    u32: tuple


class Original(NamedTuple):
    locator: ix.U32
    row: tuple
    interval: str


class Stream(NamedTuple):
    product: ad.Product
    # Per-window vectors of symbols, in the same order as the keys.
    vectors: tuple


class Packet(NamedTuple):
    example: ad.Example
    menus: tuple
    originals: tuple
    streams: tuple


class Routed(NamedTuple):
    seed: str
    access: str
    main: ad.Main
    full: tuple            # (input position, window, four (product, vector) pairs)
    heads: tuple           # (Match, original U32 object, N1 and N1b subviews)


class Stop(ValueError):
    pass


def require(ok, field):
    if not ok:
        raise Stop(field)


def same(a, b):
    if type(a) is not type(b):
        return False
    if isinstance(b, tuple):
        return len(a) == len(b) and all(same(x, y) for x, y in zip(a, b))
    return type(b) in (str, bool, int, type(None)) and a == b


def compare_support(scope, main):
    # AD2 uses opaque names for two common projections. The full roster and
    # full menu are independent references, not inferred from abbreviated keys.
    ws = scope.windows
    require(type(ws) is tuple and all(type(w) is ix.Window for w in ws), "order")
    require(same(tuple((w.name, w.final, w.L) for w in ws),
                 (("toy:skip", False, 32), ("toy:west", True, 33),
                  ("toy:east", True, 0))), "support")
    final = [(i, w) for i, w in enumerate(ws) if w.final]
    require(same(tuple(w.name for _, w in final),
                 tuple(r.scenario for r in main.rows)), "order")
    for (_, w), ref, ident, first in zip(final, main.rows, ("w", "e"), ("x", "y")):
        slots = ("toy:"+first,) + tuple("toy:slot"+str(j) for j in range(1, 31))
        out = (("toy:z",) + tuple("toy:out"+str(j) for j in range(1, 33))
               if ident == "w" else ())
        require(same(w.slots, slots) and same(w.outside, out)
                and ref.roster == "toy:order-"+ident, "roster")
        actions = (("S0",),) + tuple(("D", s) for s in slots) + tuple(
            ("R", s, o) for s in slots for o in out)
        require(same(w.common, actions), "menu_reference")
        short = ("toy:S0", "toy:D:"+first) + (("toy:R:x:z",) if out else ())
        require(same(ref.actions, short), "projection")
    require(same(scope.u32, (ix.U32("toy:west","toy:RowW","toy:SpanW"),)),
            "row_source")
    require(ws[0].original is None and ws[2].original is None, "row_scope")
    return final


def link(scope, packet):
    require(type(packet) is Packet, "packet")
    c = packet.example
    code = ad.check_synthetic(c)
    require(code == ad.OK, code)
    require(same(c.target, scope.target), "scope_seed")
    main = next(r for r in c.main if r.seed == c.target)
    final = compare_support(scope, main)
    require(type(packet.originals) is tuple and
            all(type(item) is Original for item in packet.originals)
            and same(tuple(o.locator for o in packet.originals), scope.u32), "locator")
    try:
        found = ix.match(scope.windows, packet.menus, scope.u32)
    except ix.Mismatch as e:
        raise Stop(str(e)) from None
    require(tuple(m.original_window for m in found) ==
            tuple(i for i, w in final if w.L >= 32), "head_scope")
    require(len(found) == len(packet.originals), "row_count")
    for match in found:
        item = packet.originals[match.u32_position]
        ref = next(r for r in main.rows if r.scenario == match.name)
        require(same(item.row, ref.u32) and same(item.interval, ref.interval), "original")
    products = {(p.method,p.index):p for p in c.products if p.seed == c.target}
    require(type(packet.streams) is tuple and len(packet.streams) == 4, "stream_count")
    # Streams have canonical argument roles even if the AD2 inventory is shuffled.
    for arm, stream in zip(ad.ARMS, packet.streams):
        require(type(stream) is Stream and same(stream.product, products[arm]), "arm")
        require(type(stream.vectors) is tuple and
                len(stream.vectors) == len(scope.windows), "stream_span")
    full, by_pos = [], {}
    for i, (w, m) in enumerate(zip(scope.windows, packet.menus)):
        if not w.final or w.L < 32:
            require(same(m.n1, tuple(("N1", s, q) for s in w.slots for q in range(w.L)))
                    and same(m.n1b, tuple(("N1b", q) for q in range(31*w.L))), "other_draws")
        row = []
        for j, (st, keys) in enumerate(zip(packet.streams, (m.n1,m.n1b,m.n2_0,m.n2_1))):
            symbols = st.vectors[i]
            require(type(symbols) is tuple and len(symbols)==len(keys), "vector_span")
            # N1b controls all slots together. N2 object order is slots then outside.
            moved = (w.slots if j == 1 else w.slots+w.outside if j >= 2 else None)
            for key, token in zip(keys, symbols):
                require(same(token, (st.product.members[0], w.name, key,
                                     moved if moved is not None else (key[1],))), "symbol")
            row.append((st.product, symbols))
        if w.final:
            full.append((i, w.name, tuple(row)))
            by_pos[i] = row
    heads = []
    for match in found:
        row = by_pos[match.original_window]
        a = tuple(row[0][1][p] for p in match.n1.positions)
        b = tuple(row[1][1][p] for p in match.n1b.positions)
        heads.append((match, packet.originals[match.u32_position], a, b))
    return Routed(c.target, scope.access, main, tuple(full), tuple(heads))


class ToyT3:
    """One local cohort. A spent callback is not retried even if it raises."""
    def __init__(self):
        self._used = set()

    def once(self, scope, packet, consumer):
        require(type(scope) is Scope and type(scope.target) is str and
                scope.target in ad.SEEDS, "scope")
        seed = scope.target
        require(seed not in self._used, "spent")
        require(same(scope.release, "toy:T3:release:"+seed), "release")
        require(same(scope.access, "toy:T3:access:"+seed), "access")
        route = link(scope, packet)
        require(callable(consumer), "consumer")
        self._used.add(seed)
        reply = consumer(route)
        require(same(reply, ("toy:T3:received", seed, scope.access,
                             tuple((p.method,p.index,p.seal) for p,_ in route.full[0][2]))),
                "ack")
        return "TOY_ROUTE_ONLY"
