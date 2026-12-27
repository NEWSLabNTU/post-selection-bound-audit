"""142 side only. Trusted issuer owns signature checks, independent WF pair,
phase access lock, binary handles, STOP retention and both original ACKs.
No endpoint creation, persistence of credentials, launcher or fallback.
"""
import relay30
import channel30
import split
import attach142
from census import require


def prepare(ctx, stage, *, pair, files, expires_ns):
    """The issuer retains the Offer in process. Publish only its public record."""
    a = ctx.permit
    require(stage in split.PHASES[2:6] and a['attempt'] == 1 and a['truth_join'] is False)
    require(a['phase'] == ('receive_history' if stage == 'project' else 'send_' + stage))
    spec = relay30.spec(stage, pair=pair, item13_sha256=a['item13_sha256'],
                        inventory_sha256=a['inventory_sha256'], link=a['transfer_links'][stage],
                        limit_bytes=a['transfer_limit_bytes'][stage], files=files, expires_ns=expires_ns)
    return channel30.Offer(142, spec)


def exchange_once(ctx, prior, offer, *, public241, approved_pair_sha, rx, tx,
                  authenticated_rows, project_pin):
    """Call after signed GO for this exact pair. Private prior contains projections
    and local seed results. permit.prior holds original done hashes through stage.
    Returns original ACK and separate closure evidence to the private issuer.
    """
    a = ctx.permit
    spec = offer.spec
    stage = spec['stage']
    require(offer.host == 142 and spec['item13_sha256'] == a['item13_sha256']
            and spec['inventory_sha256'] == a['inventory_sha256']
            and spec['link'] == a['transfer_links'][stage]
            and spec['limit_bytes'] == a['transfer_limit_bytes'][stage]
            and project_pin['comparison_sha256'] == a['accepted_comparison'])
    require(relay30.pair_sha(spec, public241, offer.public) == approved_pair_sha)
    earlier = split.PHASES[2:split.PHASES.index(stage)]
    channel = offer.open_once(public241, approved_pair_sha, rx, tx, prior=a['prior'],
                              prior_links=[a['transfer_links'][k] for k in earlier],
                              authenticated_rows=authenticated_rows, project_pin=project_pin)
    ack = attach142.exchange(ctx, prior, channel, stage)
    closure = channel.finish(ack)
    return ack, closure
