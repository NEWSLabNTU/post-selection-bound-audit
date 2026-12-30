"""Translate custodian-verified A24 decisions into the existing read-only callback."""
from dataclasses import dataclass
import re

from run_ab_a24_29q import Member, run_original


PURPOSE = 'CL436-A24-AutoBot'
CONTROL_ROLES = frozenset({
    'original-status', 'original-draw-receipt', 'original-common-axis', 'products',
    'input-status', 'final-ids', 'ledger-header', 'ledger-index', 'cache-index', 'folds',
})
WHOLE_CONTROL = 'authorized-control-bytes'
WHOLE_FORWARD = 'label-free-forward-archive-bytes'
WHOLE_ERROR = 'mixed-error-archive-bytes'
ACCESS = dict.fromkeys(CONTROL_ROLES, WHOLE_CONTROL)
ACCESS.update({'label-free-forward': WHOLE_FORWARD, 'mixed-error-store': WHOLE_ERROR})


@dataclass(frozen=True)
class VerifiedGrant:
    """In-memory projection of independently verified authority, with the admitted SHA in member.pin."""
    purpose: str
    access: str
    member: Member


def _identity(member):
    return member.role, member.path, member.seed, member.key


def bind_authorizer(verified_lookup):
    """Return a deny-by-default Member-to-SHA callback. The lookup performs no payload read."""
    if not callable(verified_lookup):
        raise TypeError('verified-custodian-lookup')

    def authorize(request):
        if type(request) is not Member or request.role not in ACCESS:
            return None
        grant = verified_lookup(request)
        if (type(grant) is not VerifiedGrant or grant.purpose != PURPOSE
                or grant.access != ACCESS[request.role] or type(grant.member) is not Member
                or _identity(grant.member) != _identity(request)):
            return None
        pin = grant.member.pin
        if type(pin) is not str or re.fullmatch('[a-f0-9]{64}', pin) is None:
            return None
        return pin if request.pin is None or pin == request.pin else None

    return authorize


def run_a24(issued_config_bytes, verified_custodian_lookup):
    """Use the unchanged 29Q scientific and file intake after independent authorization."""
    return run_original(issued_config_bytes, bind_authorizer(verified_custodian_lookup))
