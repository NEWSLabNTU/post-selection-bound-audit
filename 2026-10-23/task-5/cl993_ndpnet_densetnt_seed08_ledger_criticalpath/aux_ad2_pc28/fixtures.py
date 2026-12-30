"""PC only. Run isolated with no arguments. No inputs beyond local code."""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from ad2_join import Gate, Product, Common, Main, Comparison, Example, check_synthetic

# Separate fixture literals. Never read an example from a file or stdin.
M = "toy:DenseTNT"
A, B, C = "toy:alpha", "toy:beta", "toy:gamma"
YES = "SYNTHETIC_MATCH_ONLY"
MENUS = (("N1","0","toy:slot-draws"), ("N1b","0","toy:joint-draws"),
         ("N2","0","toy:S0+D+R"), ("N2","1","toy:S0+D+R"))


def source(seed):
    return ("toy:formal-B", f"toy:anchor:{seed}", f"toy:weight:{seed}")


def rows():
    letters = "abcdefghijklmnopqrstuvwxyz" + "ABCDEF"
    return (Common("toy:west", "toy:order-w", ("toy:S0","toy:D:x","toy:R:x:z"),
                   tuple(f"toy:u:{x}" for x in letters), "toy:original-interval"),
            Common("toy:east", "toy:order-e", ("toy:S0","toy:D:y"), (), "toy:na"))


def good(target=A):
    gates = tuple(Gate(M, s, f"toy:model-pass:{s}", True) for s in (A, B, C))
    items = []
    for s in (A, B, C):
        for method, i, menu in MENUS:
            key = f"{s}:{method}:{i}"
            items.append(Product(M, s, method, i, f"toy:sealed:{key}",
                                 (f"toy:piece:{key}",), source(s), menu))
    main = (Main(target, source(target), True, True, rows()),)
    return Example("toy:AD2", target, gates, tuple(items), main,
                   Comparison(target, source(target), rows()), False)


def cases():
    x = good()
    g, p, t, z = x.gates, x.products, x.main[0], x.comparison
    wide, narrow = z.rows
    other = Main(C, source(C), True, False, rows())
    mixed = x._replace(main=(t, other))

    def item(**kw):
        return x._replace(products=p[:-1]+(p[-1]._replace(**kw),))

    def main(**kw):
        return x._replace(main=(t._replace(**kw),))

    def join(**kw):
        return x._replace(comparison=z._replace(**kw))

    def first(**kw):
        return join(rows=(wide._replace(**kw), narrow))

    yield "P01", x, YES
    yield "P02", good(B), YES
    yield "P03", good(C), YES
    yield "P04", mixed, YES
    yield "P05", x._replace(products=p[::-1]), YES
    yield "G01", mixed._replace(gates=g[:-1]), "gate_set"
    yield "G02", x._replace(gates=g[:-1]+(g[-1]._replace(passed=False),)), "model_pass"
    yield "G03", x._replace(gates=g[:-1]+(g[-1]._replace(proof=g[0].proof),)), "model_pass"
    yield "G04", x._replace(gates=g[:-1]+(g[-1]._replace(seed=B),)), "gate_identity"
    yield "I01", x._replace(products=p[:-1]), "inventory"
    yield "I02", item(index="0"), "product_key"
    yield "I03", item(seed=B), "product_key"
    yield "I04", item(model="toy:else"), "product_model"
    yield "I05", item(method="N1b"), "product_key"
    yield "I06", item(members=()), "membership"
    yield "I07", item(seal=p[-2].seal), "seal"
    yield "I08", item(members=p[-2].members), "membership"
    yield "I09", item(menu="toy:S0+D+R+O"), "arm_menu"
    yield "B01", item(source=("toy:other-B",)+source(C)[1:]), "product_B"
    yield "B02", main(source=source(C)), "main_B"
    yield "B03", join(source=source(B)), "comparison_B"
    yield "T01", main(usable=False), "main_unusable"
    yield "T02", main(complete=False), "main_incomplete"
    yield "T03", main(seed=B), "main_identity"
    yield "T04", join(seed=C), "comparison_seed"
    yield "K01", join(rows=z.rows[::-1]), "scenario_order"
    yield "K02", first(actions=("toy:S0","toy:D:x","toy:R:x:q")), "action_keys"
    yield "K03", first(roster="toy:order-e"), "action_keys"
    yield "K04", first(u32=wide.u32[::-1]), "U32"
    yield "K05", first(interval="toy:alien"), "U32"
    yield "K06", join(rows=(wide,narrow._replace(u32=wide.u32))), "U32"
    yield "K07", main(rows=t.rows[::-1]), "main_keys"
    yield "D01", x._replace(requires_curve=True), "curve_dependency"


def run():
    failed = False
    counts = [0, 0]
    for name, case, expected in cases():
        got = check_synthetic(case)
        print(name, "observed="+got, "expected="+expected, flush=True)
        counts[int(expected != YES)] += 1
        failed |= got != expected
    print("shapes observed=%d expected=5 refusals observed=%d expected=28" % tuple(counts))
    if failed or counts != [5, 28]:
        raise SystemExit(1)
    print("AD2: all synthetic comparisons matched. No real inputs or issuance.")


if __name__ == "__main__":
    run()
