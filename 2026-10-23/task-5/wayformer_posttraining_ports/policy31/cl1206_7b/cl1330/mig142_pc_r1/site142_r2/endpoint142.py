"""One authorized 142 endpoint. No dial, launch, job control or stdout.
Trusted service injects two owned binary handles and its private durable
one-use commit callback. The service retains STOP on any exception.
"""
from contextlib import closing
from port30_142 import prepare, exchange_once


def complete(ctx, prior, offer, *, public241, approved_pair_sha, rx, tx,
             authenticated_rows, project_pin, commit_private):
    """After signed GO only. Close this stage's handles without waiting for PC.
    commit_private(stage, ack, closure) must durably retain both originals,
    return their administrative receipt and raise on any failure. The call
    occurs inside the custodial lock. Reconciliation is external.
    """
    with closing(rx), closing(tx):
        ack, closure = exchange_once(ctx, prior, offer, public241=public241,
                                     approved_pair_sha=approved_pair_sha, rx=rx, tx=tx,
                                     authenticated_rows=authenticated_rows, project_pin=project_pin)
        receipt = commit_private(offer.spec['stage'], ack, closure)
    return receipt
