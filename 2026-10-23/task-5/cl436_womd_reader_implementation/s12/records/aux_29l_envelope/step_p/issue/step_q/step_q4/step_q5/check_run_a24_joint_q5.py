"""Exercise only the new custodian certification and joint archive check."""
from dataclasses import replace
from hashlib import sha256
import io
from pathlib import Path
import sys
from zipfile import ZipFile

HERE = Path(__file__).resolve().parent
T5 = HERE.parents[8]
for p in (
    'cl1329_keyan11/aux_29m_a24', 'cl1329_keyan11/aux_28i', 'cl1329_keyan11/aux_28i_key',
    'cl1329_keyan11/aux_nd_28j', 'cl1329_keyan11/aux_nd_28k', 'cl1329_keyan11/aux_nd_28k_pass',
    'cl1329_keyan11/aux_29l', 'cl1329_keyan11/aux_29l_site', 'cl1329_keyan11/b2_1226',
):
    sys.path.insert(0, str(T5 / p))
sys.path[:0] = [str(HERE)] + [str(HERE.parents[i]) for i in range(4)]

from authorize_ab_a24 import PURPOSE, VerifiedGrant, WHOLE_ERROR
from run_ab_a24_29q import Member
from run_a24_joint_q5 import SCORE_COLUMNS, SCORE_PATHS, VerifiedScoreDecision, bind_joint


def pack(extra=()):
    out = io.BytesIO()
    with ZipFile(out, 'w') as z:
        for name in sorted(SCORE_COLUMNS):
            # Directory checks must not interpret these fabricated bytes as a NumPy array.
            z.writestr(name + '.npy', b'fabricated')
        for name in extra:
            z.writestr(name, b'fabricated-extra')
    return out.getvalue()


def check(label, observed, expected):
    print(f'{label}: observed={observed!r} expected={expected!r}', flush=True)
    if observed != expected:
        raise AssertionError(label)


def decline(label, call, expected):
    try:
        call()
    except ValueError as e:
        check(label, str(e), expected)
    else:
        raise AssertionError(label)


def proof(member):
    return VerifiedScoreDecision(VerifiedGrant(PURPOSE, WHOLE_ERROR, member),
                                 tuple(sorted(SCORE_COLUMNS)), True, False)


def main():
    raw = pack()
    pin = sha256(raw).hexdigest()
    requests = [Member('mixed-error-store', path, pin, seed) for path, seed in SCORE_PATHS.items()]
    path = requests[0].path
    reads = []

    def one_read(p):
        reads.append(p)
        return raw

    authorize, read = bind_joint(proof, one_read)
    check('three exact seed approvals', tuple(authorize(m) for m in requests), (pin, pin, pin))
    check('authorization does not open any score', len(reads), 0)
    check('same byte buffer returned to existing projection', read(path) is raw, True)
    decline('same admission cannot open twice', lambda: read(path), 'score-archive-admission')
    check('one physical callback', reads, [path])

    m = requests[0]
    for label, altered in (
        ('whole-file physical ban', replace(proof(m), physical_read_prohibited=True)),
        ('truth-free evidence missing', replace(proof(m), no_truth_payload=None)),
        ('incomplete six-column proof', replace(proof(m), columns=tuple(sorted(SCORE_COLUMNS))[1:])),
    ):
        authorize, read = bind_joint(lambda _: altered, one_read)
        check(label, authorize(m), None)
        decline(label + ' refuses before read', lambda: read(path), 'score-archive-admission')
    authorize, _ = bind_joint(proof, one_read)
    check('unlisted score path', authorize(replace(m, path='/fabricated/unlisted.npz')), None)
    check('authority negatives added no reads', reads, [path])

    wrong_inventory = pack(('extra.npy',))
    bad = replace(m, pin=sha256(wrong_inventory).hexdigest())
    authorize, read = bind_joint(proof, lambda _: wrong_inventory)
    check('authenticating the extra-entry fixture', authorize(bad), bad.pin)
    decline('authenticated different inventory', lambda: read(path), 'score-archive-inventory')
    authorize, read = bind_joint(proof, lambda _: wrong_inventory)
    check('authenticating only the original digest', authorize(m), m.pin)
    decline('changed bytes fail before inventory', lambda: read(path), 'score-archive-sha')


if __name__ == '__main__':
    main()
