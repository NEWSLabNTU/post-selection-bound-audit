"""ND 29Q06 independent review inside the existing authenticated boundary only.

No CLI, file loading, signing, admission, ledger write or holder-side match here.
Use only pre-authenticated modules and immutable original objects. In particular
an in-memory tuple cannot authenticate its own source. The existing original
channel must first authenticate the holder's two role-specific attestations and
their attempt and epoch. Caller must keep fields, originals and errors private.
"""
from hashlib import sha256
import json
import time

ATTEMPT = "P12_ND_29Q06"
ORDER = "ND_TWO_BYTES_29Q7"
EVIDENCE = "b6fd7a19c62a1907dc66bf99680482bcb2526cedee9689249b05e88ddea778fe"
PUBLIC = "aa9cf31659ca3c19bc8b266d31353fde74d0a6979e4bb455d3002b79491d5ca7"
ADMITTED_NS = 1798598370000000000
NAMES = ("reference_n.py", "landing_pin.py")


def require(ok, reason):
    if not ok:
        raise ValueError(reason)


def _public(wire):
    """The original JSON is a pinned comparison record only, never plan or echo."""
    require(type(wire) is bytes and sha256(wire).hexdigest() == PUBLIC, "record")
    expected = json.loads(wire)
    expected["row"] = tuple(expected["row"])
    return expected


def compare_public(I, wire, quote):
    require(I.same(_public(wire), quote), "reservation")


def open_registered(F, I, *, frame, wire):
    """Once on the original F.receive frame. I is the approved live issue module."""
    B = F.B
    require(type(frame) is B.Frame and frame.number == 12873, "frame")
    plan, quote = I.open_plan(B, frame, attempt=ATTEMPT, admitted_ns=ADMITTED_NS,
                              evidence=EVIDENCE, additional=())
    compare_public(I, wire, quote)
    require(I.same(quote, B.reservation(plan)), "independent-row")
    return plan, quote


def _lengths(names, bound, rows):
    # Only two verified byte counts. No pins, candidates or administrative buffers.
    require(type(rows) is dict and set(rows) == set(names) == set(bound), "roles")
    sizes = {}
    for role in names:
        item = rows[role]
        require(type(item) is tuple and len(item) == 2, "statement")
        n, agrees = item
        require(agrees is True, "release-confirmation")
        require(type(n) is int and n > 0, "length")
        sizes[role] = n
    return sizes


def source_sizes(K, *, bill, loader, order, authenticated_attempt,
                 authenticated_epoch, epoch, rows):
    """rows[software leaf] = (original byte length, release match).
    The original holder signs these statements against the two fixed releases.
    Order, attempt, epoch are from the authenticated context, not inferred here.
    """
    require(order == ORDER and authenticated_attempt == ATTEMPT, "order")
    require(type(epoch) is str and epoch and authenticated_epoch == epoch, "epoch")
    slots = K.slots(bill)
    bound = K.originals(loader)
    require(all(name in slots and K.pin(bound[name]) for name in NAMES), "source")
    return _lengths(NAMES, bound, rows)


def before_signature(F, I, R, H, J, M, K, O, Y, A, U, P, *, plan, quote, wire,
                     order, authenticated_attempt, authenticated_epoch, rows,
                     folder, side_receipt, client_bytes, parent_bytes, trust,
                     bill, loader, g, witness, grant_bytes, grant_cap):
    """R=port5, O=owner4. Independent holder evidence and verified software only.
    Call once after evidence and before debit. Do not pass the proposed five.
    The returned tuple stays within the original authenticated signing context.
    """
    B = F.B
    require(type(plan) is B.Plan and plan.attempt == ATTEMPT and
            plan.admitted_ns == ADMITTED_NS and plan.evidence == EVIDENCE and
            plan.additional == () and plan.frame.number == 12873, "batch")
    compare_public(I, wire, quote)
    require(I.same(B.reservation(plan), quote), "generation")
    sizes = source_sizes(K, bill=bill, loader=loader, order=order,
                         authenticated_attempt=authenticated_attempt,
                         authenticated_epoch=authenticated_epoch, epoch=trust[2], rows=rows)
    scope = I.row_scope(quote, trust, g)
    now = time.time_ns()
    require(quote["admitted_ns"] <= now < quote["row"][4], "window")
    R.current(H, J, M, K, g=g, witness=witness, terms=scope, trust=trust,
              last_check_ns=now, grant_bytes=grant_bytes, grant_cap=grant_cap)
    reviewed = R.presign(O, Y, M, A, U, P, K, folder=folder, side_receipt=side_receipt,
                         client_bytes=client_bytes, parent_bytes=parent_bytes, trust=trust,
                         bill=bill, loader=loader, original_sizes=sizes)
    fields, issuer_pin, caps = reviewed
    slots, bound = K.slots(bill), K.originals(loader)
    require(len(fields) == 5 and set(fields) == set(slots.values()) == set(caps), "slots")
    require(all(I.same(fields[slots[n]], (bound[n], sizes[n])) for n in NAMES), "pair")
    require(issuer_pin == fields[slots["issuer_n.py"]][0] and
            all(K.pin(h) and type(n) is int and n > 0 and I.same(n, caps[s])
                for s, (h, n) in fields.items()), "projection")
    require(quote["admitted_ns"] <= time.time_ns() < quote["row"][4], "window")
    return reviewed


def check_echo(I, *, wire, quote, echo, terms):
    """Only after the original desk's real debit and single I.handover.
    Never supply the public projection or a choice as independent evidence.
    """
    compare_public(I, wire, quote)
    require(I.same(quote, echo), "echo")
    I.check_terms(quote, terms)
