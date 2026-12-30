"""Review-only consistency checks for a separately reconciled dev-08 order exception.
No file, ledger, signing, scheduling, receipt serialization or network API.
The adapter and its in-memory transport are supplied by the pinned PC harness.
"""
from collections import Counter
import json
import re

SEED = 20261008
MARK = "PC08_SIMULATION_ONLY"
HEX = re.compile("[0-9a-f]{64}")
GATE_SOURCE = "15bb4751249b4d96fe25b3f5af456c051d34a7426dca7f69095738617c6a76c5"
C3 = ("formal", "RANK", "B10")
PACK = ("formal", "certificate/INDEX.json", "packing/DIFFERENCES.jsonl", "packing/receipt")
RULING = ("packing_investigation", "packing_owner", "packing_ruling", "disposition")


def need(ok, reason):
    if not ok:
        raise ValueError(reason)


def same(x, y, reason):
    def encode(x):
        return json.dumps(x, allow_nan=False, sort_keys=True, separators=(",", ":"))
    need(encode(x) == encode(y), reason)


def part(x, **want):
    for k, v in want.items():
        same(x[k], v, "field " + k)


def integer(n, lo=1):
    return type(n) is int and n >= lo


def digest(x):
    return type(x) is str and HEX.fullmatch(x) is not None


def blocked(stage):
    return dict(stage=stage, state="PC_ONLY", authorized=False, issuable=False, executable=False)


def memory(pc, trial, roles):
    need(pc.MARK == MARK and pc.SEED == SEED, "adapter domain")
    small = dict(trial)
    small["pins"] = {k: trial["pins"][k] for k in roles}
    small["blobs"] = {k: trial["blobs"][k] for k in roles}
    return pc._Memory(small, roles)


def verify_original_parents_and_evidence_before_projection(pc, trial, evidence, anchor):
    """C3 alone. Compare existing synthetic witnesses; never mint either reference."""
    mem = memory(pc, trial, C3)
    part(anchor, mark=MARK, seed=SEED, program=GATE_SOURCE)
    fixed = ("formal", "certificate", "formal_body", "certificate_body", "cache", "checkpoint",
             "windows", "ordinals", "list_sha", "reused", "job", "orders", "program",
             "rank_raw", "detail", "summary", "i01", "formal_header", "certificate_header")
    need(all(digest(anchor[k]) for k in fixed), "detached source shape")
    need(anchor["formal"] != anchor["certificate"], "index roles")
    need(anchor["formal_body"] != anchor["certificate_body"], "ledger roles")
    need(type(evidence) is dict and evidence.get("mark") == MARK, "fixture evidence")
    for k in ("rank_raw", "detail", "summary", "i01"):
        b = evidence[k]
        need(type(b) is bytes and pc.sha(b) == anchor[k], "detached " + k)
    # DETAIL content remains opaque. Its independent original digest is mandatory.
    parent, rank, b10 = (json.loads(evidence[k]) for k in ("i01", "rank_raw", "summary"))
    source = mem.read("formal")
    part(source, constructed=True, seed=SEED, pc_windows=anchor["ordinals"], pc_producer=GATE_SOURCE)
    need(mem.ref("formal")["sha256"] == anchor["formal"], "formal index")
    h = source["header"]
    part(h, packing="formal", cache_sha256=anchor["cache"], ledger_jsonl_sha256=anchor["formal_body"])
    model = dict(seed=SEED, checkpoint_sha256=anchor["checkpoint"])
    part(h["model"], **model)
    rows = source["windows"]
    counts = dict(Counter(a["kind"] for w in rows for a in w["actions"]))
    n = len(rows)
    actions = sum(counts.values())
    need(n > 0 and counts and all(type(k) is str and k for k in counts), "support")
    part(anchor, window_count=n, action_count=actions, counts=counts)
    part(parent, stage="I01", rc=0, **model, rank_sha=anchor["rank_raw"],
         inputs_receipt=anchor["reused"], list_sha=anchor["list_sha"], windows=anchor["windows"],
         ledgers={k:anchor[k+"_body"] for k in ("formal","certificate")},
         headers={k:anchor[k+"_header"] for k in ("formal","certificate")},
         indices={k:anchor[k] for k in ("formal","certificate")},
         cache=anchor["cache"], n_windows=n, actions=actions)
    same(evidence["rank_exit"], {"name":"rank","rc":0}, "rank exit")
    # Historical failures stay failures. A detached review must rebind the parent.
    part(evidence["review"], mark=MARK, i01=anchor["i01"], rank_raw=anchor["rank_raw"],
         formal=anchor["formal"], summary=anchor["summary"], detail=anchor["detail"],
         b10_rc=3, wrapper_rc=1, original_rank_bound=False, original_complete=False)
    part(rank, **model, gate="RANK", status="pass", packing="formal", windows=n, windows_total=n,
         evidence=counts, actions=actions, digest_differences=0, order_violations=0,
         ledger_jsonl_sha256=anchor["formal_body"], windows_sha256=anchor["windows"],
         program_sha256=GATE_SOURCE, labels_read=False)
    need(integer(rank["controls"]), "rank controls")
    same(rank["controls"], rank["controls_refused"], "rank rejection")
    part(b10, **model, gate="B10", status="over_line", job_sha256=anchor["job"],
         orders_sha256=anchor["orders"], detail_sha256=anchor["detail"], program_sha256=GATE_SOURCE,
         certificate_ledger_jsonl_sha256=anchor["certificate_body"], labels_read=False)
    facts = b10["facts"]
    part(facts, windows=100, actions=3200, orders=12800, orders_wanted=12800, worker_rc=[0]*8,
         base_differs_from_certificate=0)
    info = facts["informative"]
    need(integer(info) and info <= facts["orders"], "informative")
    # Preserve the logged controls, not a new test of the scientific threshold.
    for k in ("informative","controls","controls_over_1mm","over_1mm","top1_changes"):
        need(integer(facts[k],0), "count " + k)
        same(facts[k], anchor["recorded"][k], "recorded " + k)
    need(0 < facts["controls_over_1mm"] <= facts["controls"], "control evidence")
    need(0 < max(facts["over_1mm"],facts["top1_changes"]) <= info, "over_line consistency")
    binding = dict(**model, formal_sha256=anchor["formal"], cache_sha256=anchor["cache"],
                   input_window_set_sha256=anchor["ordinals"], code_sha256=GATE_SOURCE)
    shared = dict(constructed=True, scope="production", binding=binding, window_set_sha256=anchor["ordinals"])
    same(mem.read("RANK"), dict(**shared, gate="RANK", status="pass", evidence=counts,
                                raw_sha256=anchor["rank_raw"]), "RANK projection")
    same(mem.read("B10"), dict(**shared, gate="B10", status="over_line",
                               evidence=dict(informative=info, order_sha256=anchor["orders"],
                                             raw_sha256=anchor["detail"])), "B10 projection")
    return blocked("C3")


def order_preview(pc, trial, evidence, anchor, proofs, order_bytes, source):
    """C4 and the original F3 precondition only. No packing, certificate file, F3 or score slot."""
    verify_original_parents_and_evidence_before_projection(pc, trial, evidence, anchor)
    mem = memory(pc, trial, pc.BASE)
    investigation = mem.read("order_investigation")
    same(investigation["rules"], {"N1":True,"N2":True,"N3":True,"N4":True}, "original rules")
    for key in ("judgement_sha256","geometry_sha256","forward_sha256","cause_sha256"):
        need(digest(proofs[key]) and investigation[key] == proofs[key], "proof " + key)
    part(proofs, mark=MARK, d01_passed=False, b10_sha256=mem.ref("B10")["sha256"],
         investigation_sha256=mem.ref("order_investigation")["sha256"],
         reviewer_sha256=mem.ref("order_ruling")["sha256"], owner_sha256=mem.ref("order_owner")["sha256"])
    result = pc.check_f3(order_bytes, trial=trial, source=source)
    need(result["calls"] == ("check_preconditions","settled") and result["authorized"] is False
         and result["executable"] is False and set(result["lookups"]) <= set(pc.BASE), "order only")
    return dict(blocked("C4"), calls=result["calls"])


def packing_preview(pc, trial, anchor, *, packing_bytes=None, access_source=None):
    """Independent S1, then S2 if supplied. Does not simulate an F3 pass or any reading."""
    mem = memory(pc, trial, PACK if packing_bytes is None else PACK + RULING)
    part(anchor, mark=MARK, seed=SEED, support_order_equal=True)
    for role,key in zip(PACK,("formal","certificate","differences","packing")):
        same(mem.ref(role)["sha256"], anchor[key], "packing pin " + key)
    f, c = anchor["formal"], anchor["certificate"]
    need(f != c, "role alias")
    formal = mem.read("formal")
    part(formal, constructed=True, seed=SEED, pc_windows=anchor["ordinals"])
    part(formal["header"], packing="formal", cache_sha256=anchor["cache"])
    part(formal["header"]["model"], seed=SEED, checkpoint_sha256=anchor["checkpoint"])
    part(mem.read("certificate/INDEX.json"), constructed=True, seed=SEED, packing="certificate",
         checkpoint=anchor["checkpoint"], cache=anchor["cache"], pc_windows=anchor["ordinals"])
    p = mem.read("packing/receipt")
    count = sum(len(w["actions"]) for w in formal["windows"])
    need(integer(count) and integer(anchor["top1_flips"],0) and anchor["top1_flips"]<=count, "support")
    part(anchor, action_count=count)
    part(p, schema="cl787-packing-v1", formal_sha256=f, certificate_sha256=c, status="hold",
         actions=count, differences_sha256=anchor["differences"], top1_flips=anchor["top1_flips"])
    # Same fixture-only constant as the earlier adapter. No coordinate computation.
    same(p["max_xy_mm"], 2.0, "fixture coordinate")
    if packing_bytes is None:
        return blocked("S1")
    for role in RULING:
        same(mem.ref(role)["sha256"], anchor[role], "disposition pin " + role)
    part(mem.read("packing_investigation"), cause_resolved=True)
    decision = pc._join(mem, "packing", pc.excerpt(packing_bytes,"PACKING"), "packing/receipt")
    gate = pc._function(access_source, "access_gate", dict(json_verified=mem.verify,
                        coordinate_status=lambda mm: "hold" if mm == 2.0 else None, file_sha=mem.file_sha))
    actual = gate(mem.ref("packing/receipt")["path"], anchor["packing"], f, c, decision)
    same(mem.read("disposition"),actual,"saved disposition")
    part(actual,status="settled",comparison="include")
    return dict(blocked("S2"), calls=("access_gate",))
