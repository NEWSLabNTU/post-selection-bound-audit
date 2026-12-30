"""30A, Research 11, original authenticated reviewer boundary only.

Verify this module against the independent release BEFORE loading it. No CLI,
signing, transport, write, holder candidates, live identities or source members.
For the reviewer only: inputs below must come from the authorized controller
and desk, under their original locks. A value cannot authenticate its sender.
The private review section and exceptions never go to the ordinary workspace.
"""
import ast
import json
import re
import time
from hashlib import sha256
from pathlib import Path, PurePosixPath
from types import ModuleType

ROOT = Path(__file__).resolve().parent.parents[22]
LOCK = {
 "V": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/step_o/repair_o/joint_o/ready2/landing_o/step_p/step_p/step_q/step_q2/step_q3/step_q4/step_q5/step_q6/step_q7/resume/review30.py",
  "be1c24bb080b08091671cc1b0fcb2d8798d85e5811bd08496dd4b6a9ae212f9d"
 ],
 "Q": [
  "cl_mainline_coord_resume_20261226/takeover/records/nd_issue_30a.py",
  "4a78ec0124c73617a598a951d1c4fcca99b006bfdfcea9f14fbb12616d95a6c7"
 ],
 "S": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/step_o/repair_o/joint_o/ready2/landing_o/step_p/step_p/step_q/step_q2/step_q3/service_q3.py",
  "01bedb289774f01412c04cf359d55c6e33e0ca0f85320ceb17acef7bf594405d"
 ],
 "M": [
  "cl858_handoff_wayformer_review_4/ndpnet_densetnt_prep/first_seed_ledger/p12_29m/29n/next_n/step_o/ready2/issuance_o/step_p/step_q/step_q2/control_joint.py",
  "c184e9dcff045a6000564af3f680a1ff106ac155ab1f28de978d308b0b01811e"
 ],
 "A": [
  "cl858_handoff_wayformer_review_4/ndpnet_densetnt_prep/first_seed_ledger/p12_29m/29n/next_n/step_o/ready2/issuance_o/step_p/step_q/assemble.py",
  "2e4282cff7add8cebe8dde02bbe8e0ffe4bd31c099d0c928a985e942773ad5f1"
 ],
 "U": [
  "cl858_handoff_wayformer_review_4/ndpnet_densetnt_prep/first_seed_ledger/p12_29m/29n/next_n/step_o/ready2/issuance_o/step_p/step_q/owner_q2.py",
  "ea9f60f072babc3b45e5dd961d42da99254e52adae4dcf90bed950833fab83b3"
 ],
 "P": [
  "cl858_handoff_wayformer_review_4/ndpnet_densetnt_prep/first_seed_ledger/p12_29m/29n/next_n/step_o/ready2/issuance_o/step_p/owner_p.py",
  "09170a423a17b16e11e3c6c8c8cc8c81d3c489299069e99b96e8f6d32564c00a"
 ],
 "K": [
  "cl858_handoff_wayformer_review_4/ndpnet_densetnt_prep/first_seed_ledger/p12_29m/29n/next_n/step_o/ready2/issuance_o/kit_o.py",
  "d65a97df04196056bb3844cec3ce5f270d177ed36d3daed07adc717d1ded746b"
 ],
 "J": [
  "cl858_handoff_wayformer_review_4/ndpnet_densetnt_prep/first_seed_ledger/p12_29m/29n/next_n/step_o/ready2/join2.py",
  "4ae07b274eb1a494d1c9c63a1f58a02af0ccbad4f95d980d9fb23e3ebeae4a6b"
 ],
 "I": [
  "cl858_handoff_wayformer_review_4/ndpnet_densetnt_prep/first_seed_ledger/p12_29m/29n/next_n/step_o/ready2/issuance_o/step_p/step_q/step_q2/issuer_joint.py",
  "8069264860287563a34355ce77b5b9c7afd091ea74d4e4522416705e27ee5be6"
 ],
 "client": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/step_o/repair_o/joint_o/ready2/landing_o/step_p/step_p/step_q/client_q.py",
  "288dac210246e2b732e786e56125450aefe7d8423339b9d03e9585b0c11e6319"
 ],
 "parent": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/step_o/repair_o/joint_o/ready2/landing_o/step_p/step_p/step_q/parent_q.py",
  "09cd6f4d1bc0804125740bf679606768929c5b8cd10cabf54c45eed061d85a30"
 ],
 "bill": [
  "cl858_handoff_wayformer_review_4/ndpnet_densetnt_prep/first_seed_ledger/p12_29m/29n/next_n/step_o/preflight/SOFTWARE.tsv",
  "8fd6955efcbfcf06b48fab843cfd7e573ed0fe2263f9e378ed80937e6eec2790"
 ],
 "loader": [
  "cl858_handoff_wayformer_review_4/ndpnet_densetnt_prep/first_seed_ledger/p12_29m/29n2/load_n2.py",
  "fdd117e91071bbfc735b24e1cab6ecb16c506d70cc242fd9abc74d655bf4edd7"
 ],
 "old": [
  "cl1329_keyan11/ndp_s5_port/nl04/code/tree/cl436_womd_reader_implementation/k31_cl1027/cl1257_main/parent30.py",
  "25388e06669a5d84ef07cfba561617f8709fddd9a3a433f4f1178def9cb39da4"
 ],
 "sums": [
  "cl1329_keyan11/ndp_s5_port/l241/p01_SHA256SUMS.txt",
  "f6cdd5a0548677d56e652eaf97fd1da0ceb2278e14b8d53302d2ecdca83ebbb9"
 ],
 "template": [
  "cl1329_keyan11/ndp_s5_port/l241/run_p01.template.sh",
  "b2ca7d557d96c5af2b7490803a0bb90bc42bb1553f5236c61f62be030860e20d"
 ],
 "original": [
  "cl858_handoff_wayformer_review_4/ndpnet_densetnt_prep/first_seed_ledger/p12_29m/29n/next_n/step_o/ready2/issuance_o/step_p/step_q/step_q2/r2/step_q3/step_q4/step_q5/step_q6/step_q7/HANDOFF_ND_29Q7.md",
  "52f887df9265c4e354f7a992dcb9114a9b34af2db5a2c03de2dec0150796d4b8"
 ],
 "receipt": [
  "cl858_handoff_wayformer_review_4/ndpnet_densetnt_prep/first_seed_ledger/p12_29m/29n/next_n/step_o/ready2/issuance_o/step_p/step_q/step_q2/r2/step_q3/step_q4/step_q5/step_q6/step_q7/CLAIMS_HANDOFF_ND_29Q7.txt",
  "d653d8e1d7b47a8114774d4091ead09e3f72ba6605f6d57a0cecfa7a10fca9cf"
 ],
 "authority": [
  "cl_mainline_coord_resume_20261226/takeover/NDP_REVIEW_AND_WITNESS_30A.md",
  "1c65704de559654f7e69106a2f6e2964c2a520ba0b543e247181cbf311e3c399"
 ],
 "auth_receipt": [
  "cl_mainline_coord_resume_20261226/takeover/CLAIMS_NDP_REVIEW_AND_WITNESS_30A.txt",
  "68975f3ad32abcea238ec35000b6b9fde6d34f4b8da058bfec7f18d6481f4b69"
 ],
 "book": [
  "cl_mainline_coord_resume_20261226/takeover/ND_BOOK_30A.md",
  "8cc50d0d82285f56b1b0104d8333835a892b6caebcffc78aa60ba42e7d3328ba"
 ],
 "book_receipt": [
  "cl_mainline_coord_resume_20261226/takeover/CLAIMS_ND_BOOK_30A.txt",
  "ec76e44bb500e034165bb99db4a852947382152f337c5811d1890c7de36ded61"
 ],
 "wire": [
  "cl_mainline_coord_resume_20261226/takeover/records/nd_resource_30a.json",
  "aa9cf31659ca3c19bc8b266d31353fde74d0a6979e4bb455d3002b79491d5ca7"
 ],
 "F": [
  "cl_mainline_coord_resume_20261226/takeover/records/nd_frame_30a.py",
  "6fa97e6e44591fa37b17b44c7eb2dcc46f3b0e88683bdd298de0e421960f7e63"
 ],
 "B": [
  "cl_mainline_coord_resume_20261226/takeover/records/nd_book_30a.py",
  "ccb10f5ca53fec7345b070935053a89600dcab5fdcaa7b345bd4789e5b65eb0e"
 ],
 "worker": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/step_o/repair_o/joint_o/ready2/landing_o/step_p/step_p/step_q/step_q2/step_q3/worker_q3.py",
  "dfcfdeefa75a2b8857c946cc8e95b09bfb4b12cfe7c4d18b20251034eeba0562"
 ]
}
REVIEW = frozenset(('approved_fields','issuer_pin','trust','grant_cap','unit','rows','extra'))


def _ok(cond, field):
    if not cond:
        raise ValueError(field)


def _read(key):
    rel, pin = LOCK[key]
    p = ROOT / rel
    _ok(p.is_absolute() and p.resolve(strict=True) == p and p.is_file(), 'software')
    b = p.read_bytes()
    _ok(sha256(b).hexdigest() == pin, 'release')
    return b


def _load(key):
    _ok(key in ('V','Q','S','M','A','U','P','K','J'), 'module')
    p = ROOT / LOCK[key][0]
    m = ModuleType('independent_30a_' + key)
    m.__file__ = str(p)
    exec(compile(_read(key), str(p), 'exec', dont_inherit=True), vars(m))
    return m


def _confirmed(doc, receipt):
    lines = _read(receipt).decode('utf-8-sig').splitlines()
    _ok(lines[-1] == 'RESULT: PASS' and
        lines[1] == 'draft sha256 after fill: ' + LOCK[doc][1], 'receipt')
    return _read(doc).decode('utf-8-sig').splitlines()


def _sources(V, K, bill, loader):
    # Only software claims in the named original signed handoff.
    _confirmed('authority', 'auth_receipt')
    _confirmed('book', 'book_receipt')
    proof = _confirmed('original', 'receipt')
    _ok(V.ATTEMPT in proof[0] and 'P12_ND_29Q_AUDIT06' in proof[3]
        and '序号 1，control-supervise' in proof[3], 'index')
    statement = proof[6]
    _ok(V.ORDER in statement and '两项均与独立发布锁相符' in statement, 'original')
    rows = {}
    for name in V.NAMES:
        n, = re.findall(re.escape(name) + r' 为 ([1-9][0-9]*) 字节', statement)
        rows[name] = (int(n), '两项均与独立发布锁相符' in statement)
    names, original = K.slots(bill), K.originals(loader)
    _ok(set(original) == set(V.NAMES) and set(names) == set(V.NAMES) | K.THREE, 'slots')
    return rows


def _reference():
    # The approved installation address, from ordinary installation records only.
    template = _read('template').decode('utf-8-sig').splitlines()
    root, = (s[2:].strip().strip('"').strip("'") for s in template if s.startswith('R='))
    sums = _read('sums').decode('utf-8-sig').splitlines()
    h, rel = sums[44].split()
    parent_hash, p = sums[51].split()
    original, = (ast.literal_eval(n.value) for n in ast.parse(_read('old')).body
                 if isinstance(n, ast.Assign) and getattr(n.targets[0], 'id', None) == 'REF_SHA')
    _ok(h == original and parent_hash == LOCK['old'][1] and
        str(PurePosixPath(p).with_name('ledger_refs.json')) == rel and
        rel.startswith('code/') and '..' not in PurePosixPath(rel).parts, 'install')
    return str(PurePosixPath(root) / rel), original


def check_reference(listed):
    """In custody. Compare only the two approved admin fields, never open the target."""
    _ok((listed['reference'], listed['reference_sha']) == _reference(), 'reference')


def _versions():
    V, Q, S, M, A, U, P, K, J = map(_load, ('V','Q','S','M','A','U','P','K','J'))
    Q.check(S=S, M=M, A=A, U=U, P=P, K=K, J=J)
    _ok(S.GUARD == Q.PINS['worker'] == LOCK['worker'][1] and
        M.BASE == LOCK['I'][1] and M.CLIENT == LOCK['client'][1] and
        M.PARENT == LOCK['parent'][1] and Q.PINS['B'] == LOCK['B'][1], 'dependencies')
    return V, Q, S, M, A, U, P, K, J


def _window(V, quote):
    _ok(quote['admitted_ns'] == V.ADMITTED_NS <= time.time_ns() < quote['row'][4], 'admission')


def _identity(Q, V, J, index, epoch, trust):
    _ok(Q.same(index, dict(cell='NDPNet', purpose='control-supervise',
                           attempt=V.ATTEMPT, domain='P12_ND_29Q_AUDIT06', sequence=1)), 'index')
    _ok(type(epoch) is str and epoch and type(trust) is tuple and len(trust) == 3
        and J.absolute(trust[0]) and J.pin(trust[1]) and trust[2] == epoch, 'trusted-view')


def _five(Q, K, bill, loader, sizes, result):
    fields, issuer, caps = result
    names, pins = K.slots(bill), K.originals(loader)
    _ok(len(fields) == 5 and set(fields) == set(names.values()) == set(caps), 'five')
    _ok(all(Q.same(fields[names[n]], (pins[n], sizes[n])) for n in pins), 'originals')
    _ok(issuer == fields[names['issuer_n.py']][0] and
        all(K.pin(h) and K.pos(n) and Q.same(caps[s], n) for s, (h, n) in fields.items()), 'sizes')
    return {k: (h, n, caps[k]) for k, (h, n) in fields.items()}, issuer


def _typed(v):
    if type(v) is tuple:
        return {'$tuple': [_typed(x) for x in v]}
    if type(v) is dict:
        _ok(all(type(k) is str and not k.startswith('$') for k in v), 'key')
        return {k: _typed(x) for k, x in v.items()}
    _ok(type(v) in (str, int), 'field')
    return v


def review(*, F, plan, quote, index, epoch, trust, grant_cap, control,
           private_extra, private_reflected):
    """Return only the authorized review section as bytes in the original channel.

    F and plan belong to the desk's single connect, no second frame or debit.
    trust is the independently authenticated (view, digest, epoch) from the
    controller. Supply actual Q.controls charges, never default unknowns to 0.
    join8.complete checks the other side's real grant and pair afterwards.
    """
    V, Q, S, M, A, U, P, K, J = _versions()
    _ok(Path(F.__file__).resolve(strict=True) == ROOT / LOCK['F'][0] and
        Path(F.B.__file__).resolve(strict=True) == ROOT / LOCK['B'][0], 'desk')
    _read('F')
    Q.check(B=F.B)
    _ok(F.BOOK_PIN == LOCK['B'][1] and type(plan) is F.B.Plan and
        plan.attempt == V.ATTEMPT and plan.admitted_ns == V.ADMITTED_NS and
        plan.evidence == V.EVIDENCE and plan.additional == () and
        type(plan.frame) is F.B.Frame and plan.frame.number == 12873 and
        plan.frame.unit == 4096, 'plan')
    V.compare_public(Q, _read('wire'), quote)
    _ok(Q.same(F.B.reservation(plan), quote), 'desk-generation')
    _identity(Q, V, J, index, epoch, trust)
    _window(V, quote)
    bill, loader = _read('bill'), _read('loader')
    attested = _sources(V, K, bill, loader)
    sizes = V.source_sizes(K, bill=bill, loader=loader, order=V.ORDER,
                           authenticated_attempt=index['attempt'], authenticated_epoch=epoch,
                           epoch=trust[2], rows=attested)
    bound = M.Bound(_read('client'), M.CLIENT, _read('parent'))
    assembly, controller = S.augment(A, bound, trust)
    built = U.independent(P, K, controller, assembly, bill=bill, loader=loader,
                          original_sizes=sizes, trust=trust)
    fields, issuer = _five(Q, K, bill, loader, sizes, built)
    gross, present = control
    for a, b in ((gross, present), (private_extra, private_reflected)):
        _ok(all(x <= y for x, y in zip(Q.nonnegative(b), Q.nonnegative(a))), 'reflected')
    _ok(K.pos(grant_cap), 'grant-cap')
    unit = plan.frame.unit
    rows, extra = U.reserve(P, K, bill=bill, unit=unit, approved_fields=fields,
                            grant_cap=grant_cap, control_extra=gross, private_extra=private_extra,
                            control_reflected=present, private_reflected=private_reflected)
    Q.validate(rows, unit)
    part = dict(approved_fields=fields, issuer_pin=issuer, trust=trust,
                grant_cap=grant_cap, unit=unit, rows=rows, extra=extra)
    _ok(set(part) == REVIEW, 'section')
    _window(V, quote)
    return json.dumps(_typed(part), sort_keys=True, allow_nan=False,
                      separators=(',', ':')).encode('ascii')
