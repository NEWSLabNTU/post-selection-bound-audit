"""Dev-only routing of authenticated metadata. No reader, arithmetic, authority or CLI."""
from dataclasses import dataclass

PLAN = '405f50ad76e8516c7698a1e8c42f4221807cf4481e0422e272f9b4ee0f99a69e'
SYSTEMS = (20261006, 20261007, 20261008)
DOMAIN = ('Wayformer','nuPlan','dev')
PURPOSE = 'B4/same-top1/reoptimize-legal-replacements'
ROUTES = ('existing-column','approved-stock')
# These are required semantics, not guessed producer field names.
COLUMN = ('same-top1-maximum','common-support','registered-weighting','registered-band-status')
STOCK = ('ordered-window','recording-day-city','eligible-with-structural-zeros',
         's0-and-complete-legal-replacements','stored-top1-identity','registered-loss-or-gain')


class Unbound(RuntimeError):
    pass


def check(ok, label):
    if not ok:
        raise Unbound(label)


@dataclass(frozen=True)
class Source:
    domain: tuple
    seed: int
    plan: str
    purpose: str
    version: str
    artifact: str
    producer: str
    support: str
    metric_and_weighting: str
    # Tuple of (semantic role, original name) pairs, authenticated by the custodian.
    fields: tuple


@dataclass(frozen=True)
class Order:
    source: Source
    route: str
    approval: str
    consumer: str


def bind(seed, intended_route, authorized, observed, endpoint):
    """No conversion between routes. Neither an ID nor this call gives permission.
    authorized is supplied independently from the authenticated authorization
    record. observed is the original domain's administrative attestation.
    """
    check(type(authorized) is Order and type(observed) is Source, 'no independent order')
    check(type(authorized.approval) is str and authorized.approval, 'no authority')
    check(intended_route in ROUTES and authorized.route == intended_route, 'route')
    check(seed in SYSTEMS and type(seed) is int and observed.seed == seed, 'seed')
    check(observed.domain == DOMAIN and observed.plan == PLAN, 'domain or plan')
    check(observed.purpose == PURPOSE, 'wrong estimand')
    check(authorized.source == observed, 'source identity')
    check(all(type(x) is str and x for x in
              (observed.version,observed.artifact,observed.producer,observed.support,
               observed.metric_and_weighting,authorized.consumer)), 'provenance')
    roles = COLUMN if intended_route == ROUTES[0] else STOCK
    check(tuple(k for k,v in observed.fields)==roles and
          all(type(v) is str and v for k,v in observed.fields), 'field map')
    check(authorized.consumer == endpoint.identity, 'consumer')
    # No column lookup, table inspection or reduction here. Only hand over the
    # bound selector. The original endpoint independently enforces use count.
    return (endpoint.bind_column if intended_route == ROUTES[0]
            else endpoint.bind_registered_reduction)(authorized)
