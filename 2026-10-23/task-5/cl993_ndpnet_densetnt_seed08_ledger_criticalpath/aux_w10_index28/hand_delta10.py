"""One pass over fictional W10 keys. Independent hand oracles, no CLI inputs."""
from pathlib import Path
import sys
sys.path.insert(0, str(Path(__file__).resolve().parent))
from index10 import U32, Window, Menu, Head, Match, Mismatch, match, compare

# L=33, one omitted local draw per slot. The holes, not computed by the
# production formula, were tabulated by hand. The last slot starts at 990.
HOLES = (32,65,98,131,164,197,230,263,296,329,362,395,428,461,494,527,
         560,593,626,659,692,725,758,791,824,857,890,923,956,989,1022)
ONE = tuple(k for k in range(1023) if k not in HOLES)
ALL = tuple(range(992))
SLOTS = tuple("toy:q"+c for c in "ZYXWVUTSRQPONMLKJIHGFEDCBAabcde")
TAGS = ("toy:yarrow","toy:fern","toy:zeta","toy:alpha")
ORIG = (U32(TAGS[0],"toy:oldY","toy:bandY"),
        U32(TAGS[2],"toy:oldZ","toy:bandZ"),
        U32(TAGS[3],"toy:oldA","toy:bandA"))
EXPECTED = (
    Match(2,TAGS[2],Head("N1",ONE),Head("N1b",ALL),1,ORIG[1]),
    Match(3,TAGS[3],Head("N1",ALL),Head("N1b",ALL),2,ORIG[2]),
)


def make():
    windows, menus = [], []
    for i, (length, bit, orig) in enumerate(((31,True,None),(32,False,None),
                                               (33,True,ORIG[1]),(32,True,ORIG[2]))):
        outside = tuple("toy:v"+str(j) for j in reversed(range(length)))
        common = [("S0",)]
        designs = []
        for slot in SLOTS:
            common.append(("D",slot))
            for draw, obj in enumerate(outside):
                common.append(("R",slot,obj))
                designs.append(("N1",slot,draw))
        actions = tuple(common)
        windows.append(Window(TAGS[i], bit, length, SLOTS, outside, actions, orig))
        menus.append(Menu(TAGS[i], tuple(designs),
                          tuple(("N1b", q) for q in range(len(designs))),
                          actions, actions))
    return tuple(windows), tuple(menus)


def altered(seq, i, x):
    return seq[:i]+(x,)+seq[i+1:]


def cases():
    w, m = make()
    yield "P", "TOY_INDEX_MATCH", w, m, ORIG, EXPECTED
    z, a = EXPECTED
    # Mutations of just one submitted projection field. Same numeric width.
    def projection(name, code, first=z, last=a):
        return name, code, w, m, ORIG, (first,last)
    yield projection("H1", "N1_positions", z._replace(n1=Head("N1",ALL)))
    yield projection("H2", "N1b_positions", z._replace(n1b=Head("N1b",ONE)))
    yield projection("H3", "N1_positions", last=a._replace(n1=a.n1b))
    yield projection("H4", "N1b_positions", z._replace(
        n1b=Head("N1b",ALL[:-1]+(992,))))
    yield projection("S1", "support", z._replace(original_window=0))
    yield projection("S2", "support", z._replace(name=TAGS[1]))
    # One changed support bit. Original unfiltered positions are still present.
    yield "S3", "support", altered(w,2,w[2]._replace(final=False)),m,ORIG,EXPECTED
    yield projection("U1", "U32_positions", z._replace(u32_position=0))
    yield "U2", "U32_missing", w, m, ORIG[:1]+ORIG[2:], EXPECTED
    yield "U3", "U32_identity", w, m, altered(ORIG,1,ORIG[1]._replace(
        interval="toy:bandA")), EXPECTED
    yield "U4", "U32_identity", w, m, altered(ORIG,1,ORIG[1]._replace(
        row="toy:oldA")), EXPECTED

    def vector(name, code, i, **kw):
        return name, code, w, altered(m,i,m[i]._replace(**kw)), ORIG, EXPECTED
    yield vector("K1","window_order",2,window=TAGS[3])
    yield vector("K2","N1_keys",2,n1=altered(m[2].n1,33,m[2].n1[32]))
    yield vector("K3","N1b_keys",2,n1b=altered(m[2].n1b,991,m[2].n1b[992]))
    yield "K4","roster",altered(w,2,w[2]._replace(L=32)),m,ORIG,EXPECTED
    yield vector("N1","N2_0",0,n2_0=m[0].n2_0[1:])
    yield vector("N2","N2_1",2,n2_1=altered(m[2].n2_1,1,("O",SLOTS[0])))
    yield vector("N3","N2_0",2,n2_0=altered(m[2].n2_0,2,("R",SLOTS[0],"toy:alien")))
    yield vector("N4","N2_1",3,n2_1=altered(m[3].n2_1,2,m[3].n2_1[3]))
    yield vector("N5","N2_0",1,n2_0=m[1].n2_0+(("O",SLOTS[1]),))
    yield "N6","reference_actions",altered(w,2,w[2]._replace(
        common=altered(w[2].common,2,w[2].common[3]))),m,ORIG,EXPECTED


def run():
    bad = False
    n = 0
    for label, expected, w, m, original, proposed in cases():
        try:
            result = match(w, m, original)
            observed = compare(result, proposed)
            if label == "P":
                for a, b in zip(result, EXPECTED):
                    actual = (a.original_window, len(a.n1.positions),
                              a.n1.positions[32], a.n1.positions[-1],
                              len(a.n1b.positions), a.n1b.positions[32],
                              a.n1b.positions[-1], a.u32_position)
                    hand = ((2,992,33,1021,992,32,991,1) if b.original_window == 2
                            else (3,992,32,991,992,32,991,2))
                    print("toy offsets observed=",actual,"expected=",hand)
                    bad |= actual != hand
        except Mismatch as exc:
            observed = exc.args[0]
        print(label,"observed="+observed,"expected="+expected,flush=True)
        bad |= observed != expected
        n += 1
    print("fixture cases observed=",n,"expected=",22)
    if bad or n != 22:
        raise SystemExit(1)


if __name__ == "__main__":
    run()
