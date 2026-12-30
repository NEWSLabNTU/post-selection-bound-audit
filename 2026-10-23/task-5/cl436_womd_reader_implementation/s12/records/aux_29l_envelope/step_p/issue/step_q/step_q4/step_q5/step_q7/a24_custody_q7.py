"""Bind independently verified original-custodian records to the existing Q5 call."""
from dataclasses import dataclass

from authorize_ab_a24 import PURPOSE, VerifiedGrant, WHOLE_ERROR, WHOLE_FORWARD
from run_ab_a24_29q import Member
from run_a24_joint_q5 import VerifiedScoreDecision, run_a24_joint


@dataclass(frozen=True)
class ScoreCustody:
    """Projection of an authenticated original custodian record, not a declaration form."""
    member: Member
    evidence_ref: str
    columns: tuple
    no_truth_payload: bool
    physical_read_prohibited: bool


def _matches(grant, request, scope):
    return (type(grant) is VerifiedGrant and grant.purpose == PURPOSE
            and grant.access == scope and type(grant.member) is Member
            and grant.member == request)


def bind_custody(control_and_score_grant, score_custody, forecast_grant):
    """Use three existing, independently authenticated sources of decisions."""
    if not all(callable(lookup) for lookup in (control_and_score_grant, score_custody, forecast_grant)):
        raise TypeError('original-custodian-lookups')

    def lookup(request):
        if type(request) is not Member:
            return None
        if request.role == 'label-free-forward':
            grant = forecast_grant(request)
            return grant if _matches(grant, request, WHOLE_FORWARD) else None
        grant = control_and_score_grant(request)
        if request.role != 'mixed-error-store':
            return grant
        if not _matches(grant, request, WHOLE_ERROR):
            return None
        custody = score_custody(request)
        if (type(custody) is not ScoreCustody or type(custody.member) is not Member
                or custody.member != request
                or type(custody.evidence_ref) is not str or not custody.evidence_ref.strip()):
            return None
        return VerifiedScoreDecision(grant, custody.columns, custody.no_truth_payload,
                                     custody.physical_read_prohibited)

    return lookup


def run_a24_from_custody(issued_config, control_and_score_grant, score_custody, forecast_grant):
    """Invoke the already accepted joint read-only route, with no self-authorization."""
    lookup = bind_custody(control_and_score_grant, score_custody, forecast_grant)
    return run_a24_joint(issued_config, lookup)
