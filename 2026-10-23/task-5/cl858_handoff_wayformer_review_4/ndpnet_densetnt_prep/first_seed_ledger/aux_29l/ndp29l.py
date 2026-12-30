"""NDPNet adapter for one_pass_k. In-memory only. No model or file access."""
from dataclasses import dataclass
import one_pass_k as op

BASE = frozenset("id fold F0-29.C_eval F0-29.S F0-29.N6 F0-29.W1 F0-29.W4 F0-29.W2".split())
BITS = frozenset(("F0-29.S_abstain", "F0-29.N6_abstain"))
CG = "F0-29.other_totals.CG|F0"
COUNTS = frozenset(("nR", "outside_length"))
FIELDS = BASE | BITS | COUNTS | {CG}


@dataclass(frozen=True)
class Frame:
    row: object
    counts: object = None

    @classmethod
    def measured(cls, row, legal_R):
        """At the already guarded decoder only. legal_R is its original R block."""
        return cls(row, (len(legal_R), len(row["outside"])))


def _rows(stream, fields, counts, reference, primary):
    for frame in stream:
        row = frame.row
        k = row["id"]
        f = row["F0-29"]
        arm = {key: f[key] for key in ("C_eval", "S", "N6", "W1", "W4", "W2")}
        if CG in fields:
            op.need("other_totals" in f and "CG|F0" in f["other_totals"], "nd-CG")
            arm["other_totals"] = {"CG|F0": f["other_totals"]["CG|F0"]}
        for name in ("S_abstain", "N6_abstain"):
            if "F0-29." + name in fields:
                op.need(name in f and type(f[name]) is bool, "nd-" + name)
                arm[name] = f[name]
        if counts is not None:
            pair = frame.counts
            op.need(type(pair) is tuple and len(pair) == 2 and
                    all(type(v) is int and v >= 0 for v in pair), "nd-counts")
            nr, length = pair
            op.need((nr > 0) == (length > 0), "nd-eligibility")
            if not primary:
                op.need(k in reference and reference[k] == pair, "nd-cross-seed")
            op.need(k not in counts, "nd-duplicate")
            counts[k] = pair
        yield {"id": k, "fold": row["fold"], "F0-29": arm}


def source(bound, held, decode):
    """Use via op.reduce_once with independently bound Scope.
    decode(fields) -> stable (seed, original_gate, one-use iterable of Frame).
    The owner retains original index, menu, S_action and source/version guards.
    Only lengths may cross from the existing decoder, never a second stream.
    """
    op.need(bound.axis.model == "NDPNet", "nd-model")
    inventory = FIELDS.intersection(held)
    used = False

    def take(fields):
        nonlocal used
        op.need(not used, "nd-consumed")
        op.need(BASE <= fields <= inventory, "nd-fields")
        counted = bool(fields & COUNTS)
        op.need(not counted or COUNTS <= fields, "nd-count-pair")
        used = True
        packets = []
        reference = {} if counted else None
        for i, (seed, gate, stream) in enumerate(decode(fields)):
            counts = reference if not i else ({} if counted else None)
            payload = _rows(stream, fields, counts, reference, i == 0)
            packets.append((seed, gate, payload, counts))
        return tuple(packets)

    return op.Source(bound, inventory, take)
