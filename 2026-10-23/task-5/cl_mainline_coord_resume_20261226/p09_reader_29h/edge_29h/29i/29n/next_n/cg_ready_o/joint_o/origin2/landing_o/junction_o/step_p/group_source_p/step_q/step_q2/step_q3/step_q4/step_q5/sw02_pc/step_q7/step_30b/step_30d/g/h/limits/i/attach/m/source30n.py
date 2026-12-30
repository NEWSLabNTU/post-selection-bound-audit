"""P09_CG_30N01 only. In-process increment to the original trusted intake.
No action on import. Use only inside the separately admitted transaction.
The source gets the two existing method surfaces, never the private roots.
"""
import json
from types import SimpleNamespace

BATCH = 'P09_CG_30N01'
SEEDS = (20261006, 20261007, 20261008)
ISSUES = tuple(f'{BATCH}_{seed}' for seed in SEEDS)


def source_roles(*, s, origin, body30j, custody, witness, runtime,
                 signed_bodies, approved_bodies, admin, observed_admin, read_checked):
    """Bind inside CL812, not the host. s is the original cg_supervisor_o.
    signed_bodies: coordinator originals. approved_bodies: CL812's separate r3 copy.
    admin: original custody journal with BATCH as the admitted single key.
    observed_admin: the same journal identity from independent custody, not
    a second journal. Matching Root values do not authenticate a role.
    read_checked: authenticated independent lookup for this admitted context,
    returning the original order2 checked record. It cannot be a caller assertion.
    No site permission is granted by this function.
    """
    need = s.need
    need(custody is not witness and callable(read_checked), 'independent roles')
    need(type(admin) is type(observed_admin) is s.Root and admin == observed_admin,
         'journal identity')
    need(s.valid_hash(runtime) and tuple(origin.SEEDS) == SEEDS, 'runtime or order')
    for bodies in (signed_bodies, approved_bodies):
        need(type(bodies) is tuple and len(bodies) == 3 and
             all(type(raw) is bytes and raw for raw in bodies), 'originals')
    need(signed_bodies == approved_bodies, 'different issue')
    # The original Batch holds its own lock through all three calls.
    stage = 'new'
    checked = None
    expected = None

    def preflight(context):
        nonlocal stage, checked, expected
        need(stage == 'new', 'preflight spent')
        stage = 'stop'
        receipts = tuple(json.loads(raw) for raw in approved_bodies)
        bases = [row['source_basis'] for row in receipts]
        need(all(s.valid_hash(pin) for pin in bases), 'source commitment')
        all_sources = [list(row) for row in zip(SEEDS, ISSUES, bases)]
        for seed, issue, row in zip(SEEDS, ISSUES, receipts):
            need((row['batch'], row['seed'], row['issue']) == (BATCH, seed, issue)
                 and row['all_sources'] == all_sources and row['profile'] == 'BOUND_DEV'
                 and row['owner_decision'] == origin.DECISION and row['application'] == origin.ORDER
                 and row['registration'] == origin.PLAN and row['program'] == origin.ENGINE
                 and row['page'] == origin.FROZEN_PAGE and row['arm'] == origin.ARM, 'issued scope')
        expected = origin.canon(dict(batch=BATCH, owner=origin.DECISION, scope=origin.ORDER,
            page=origin.FROZEN_PAGE, program=origin.ENGINE, registration=origin.PLAN,
            policy=origin.POLICY, runtime=runtime, sources=[list(x) for x in zip(SEEDS, bases)]))
        need(type(context) is bytes and context == expected, 'batch context')
        need(observed_admin.checked() == admin.checked(), 'different journals')
        # Only the checked prefix exists now. No later proof, ticket or worker ID.
        record = read_checked(context)
        need(type(record) is dict and set(record) == {'at','event','sources','software','protection'}
             and type(record['at']) is int and record['at'] > 0 and s.valid_hash(record['event'])
             and all(record[k] is True for k in ('sources','software','protection')),
             'independent preflight')
        checked = s.wire(record)
        stage = 'checked'
        return True

    def reserve_batch(context):
        nonlocal stage
        need(stage == 'checked', 'batch not ready')
        stage = 'stop'
        need(type(context) is bytes and context == expected, 'reservation context')
        # One authoritative batch key, not three independent creations.
        # The lines become originals only on exclusive creation and durable readback.
        slots = tuple(s.wire(dict(batch=BATCH, seed=seed, issue=issue,
                      context=s.digest(context), checked=s.digest(checked),
                      authorization=s.digest(raw)))
                      for seed, issue, raw in zip(SEEDS, ISSUES, signed_bodies))
        contents = b''.join(slots)
        s._once(admin, BATCH, contents)
        original = s._exact(admin, BATCH, contents)
        rows = body30j.attach(BATCH, ISSUES, signed_bodies,
                              tuple(original.splitlines(keepends=True)))
        stage = 'written'
        return rows

    def reservations(context, rows):
        nonlocal stage
        need(stage == 'written', 'no unobserved reservation')
        stage = 'stop'
        need(type(context) is bytes and context == expected, 'witness context')
        # Reopen through independent custody. No writer's buffer, claimed hash
        # or reconstructed slot is used as the readback.
        original = s._read(observed_admin, BATCH)
        slots = original.splitlines(keepends=True)
        need(len(slots) == 3 and type(rows) is tuple and len(rows) == 3, 'batch coverage')
        seen = set()
        for seed, issue, approved, slot, row in zip(SEEDS, ISSUES, approved_bodies, slots, rows):
            need(type(row) is tuple and len(row) == 4 and type(row[0]) is int and
                 type(row[1]) is str and type(row[2]) is bytes and type(row[3]) is bytes and
                 row == (seed, issue, approved, slot), 'original pair')
            need(slot == s.wire(dict(batch=BATCH, seed=seed, issue=issue,
                 context=s.digest(expected), checked=s.digest(checked),
                 authorization=s.digest(approved))), 'independent slot binding')
            seen.update((s.digest(approved), s.digest(slot)))
        need(len(seen) == 6, 'nonunique originals')
        stage = 'verified'
        return True

    # Preserve the original subsequent methods, including all independent
    # capture, binding, predecessor and release checks. No call to prepare here.
    return dict(batch=BATCH,
        custody=SimpleNamespace(reserve_batch=reserve_batch,
            reserve_public_inputs=custody.reserve_public_inputs,
            verified=custody.verified, attest=custody.attest),
        witness=SimpleNamespace(preflight=preflight, reservations=reservations,
            input_scope=witness.input_scope, same_document=witness.same_document,
            captured=witness.captured, projections=witness.projections,
            bindings=witness.bindings, previous=witness.previous, release=witness.release))
