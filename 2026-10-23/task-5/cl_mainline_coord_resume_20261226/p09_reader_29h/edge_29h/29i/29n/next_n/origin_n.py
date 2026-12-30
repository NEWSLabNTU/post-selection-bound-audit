"""P09 detached verification inside the already authenticated independent loader.

No CLI, path, signing, key discovery or authority issuance. Only for an
immutable control already authenticated and explicitly scoped by the original
keeper to this P09 readback. See SCOPE_NEXT.txt. An arbitrary file digest
or grant asserted by the sender is never a valid trust input.
"""
from hashlib import sha256
import json
import re

from bind29n2 import Registration
from file29 import require
from registry29i import Registry, Snapshot, _pin


def _unique(pairs):
    obj = dict(pairs)
    require(len(obj) == len(pairs), 'ambiguous control')
    return obj


def _exclude_old(raw):
    # Negative evidence only. Do not infer a positive P09 schema from JSON.
    try:
        item = json.loads(raw, object_pairs_hook=_unique)
    except (ValueError, UnicodeError):
        return
    if type(item) is dict:
        require(not (item.get('scope') == 'Wayformer-nuPlan-7b' and 'phase' in item),
                'phase permit')
        require(item.get('state') not in ('SOFTWARE_ONLY', 'PROPOSAL_ONLY'),
                'administrative record')


def bind(*, reference, coordinator, principal, approval_sha256, registrations, clearance, clock):
    """Return direct_n's verify(raw, reference), never a grant.

    The loader pins the authenticated original P09 control digest independently
    before reading the target. Two protected zero-argument accessors are
    already scoped to the issue. They may neither inspect the candidate nor
    acquire the mutex. See the handoff for the original parties and contracts.
    """
    require(all(type(v) is str and v.strip() for v in (reference, coordinator, principal))
            and type(approval_sha256) is str and re.fullmatch('[0-9a-f]{64}', approval_sha256)
            and callable(clock) and callable(registrations) and callable(clearance)
            and registrations is not clearance, 'missing origin binding')

    def verify(raw, key):
        require(type(key) is str and key == reference, 'foreign control')
        require(type(raw) is bytes and raw and sha256(raw).hexdigest() == approval_sha256,
                'control bytes')
        _exclude_old(raw)
        result = registrations()
        require(type(result) is tuple and len(result) == 2 and type(result[0]) is str
                and result[0] == coordinator, 'original custodian')
        issuer, entries = result
        require(type(entries) is tuple and len(entries) == 1
                and type(entries[0]) is tuple and len(entries[0]) == 2, 'original count')
        digest, row = entries[0]
        require(type(digest) is str and digest == approval_sha256
                and type(row) is Registration, 'registration origin')
        activation = row.issue.activation
        identity = _pin(activation, principal)
        require(activation.reference == reference and type(row.purpose) is str
                and row.authorized is True and row.revoked is False, 'inactive entry')
        evidence = clearance()
        require(type(evidence) is tuple and len(evidence) == 2
                and type(evidence[0]) is str and evidence[0] == approval_sha256
                and type(evidence[1]) is Snapshot, 'missing original clearance')
        live = evidence[1]
        require(_pin(live.activation, principal) == identity, 'different clearance')
        # Reuse original principal, purpose, half-open time and withdrawal semantics.
        permit = Registry(principal, activation, lambda: live, clock=clock).current()
        require(permit.purpose == row.purpose, 'different purpose')
        return issuer, (row,)

    return verify
