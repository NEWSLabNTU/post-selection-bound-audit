"""PC-only 142 binding for channel30.verified_channel r2. Replaces
site142_r2/endpoint142.py and its exchange_once path. Keep r2 attach142.py
and port30_142.prepare. No endpoint creation, signature authority or launch.
"""
from contextlib import closing
import attach142
import channel30
from census import require
from port30_142 import prepare


def complete(ctx, prior, offer, *, public241, approved_pair_sha, rx, tx,
             authenticated_rows, project_pin, inventory_sha, permit_sha,
             permit_pins, persist, prior_pins):
    """Inside the issuer lock after signed GO. Caller supplies independent
    project digest/count pin, signed prefix, owned handles and durable
    persist(closure) returning True after readback. Preserve the raw ack as
    the private phase result. Any failure requires the original STOP path.
    """
    with closing(rx), closing(tx):
        require(offer.host == 142)
        with channel30.verified_channel(
            ctx, inventory_sha, permit_sha, local=offer, peer_public=public241,
            pair_sha256=approved_pair_sha, rx=rx, tx=tx,
            authenticated_rows=authenticated_rows, project_pin=project_pin,
            permit_pins=permit_pins, persist=persist
        ) as channel:
            if offer.spec['stage']=='project':
                require(prior_pins is None)
            else:
                import prior30
                require(prior_pins['permit'] not in permit_pins.values())
                prior30.send(ctx,offer.spec['stage'],prior_pins,prior,channel)
            ack = attach142.exchange(ctx, prior, channel, offer.spec['stage'])
            channel.finish(ack)
    return ack
