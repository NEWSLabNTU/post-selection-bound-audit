"""WF A13 dates. No process creation, endpoint keys, files, log or cleartext.
Use only inside the existing PC custodian under the original exclusive lock.
The custodian owns authenticated endpoints, bounded calls and durable STOP.
"""
import hashlib
import json
import re
import time

DOMAIN='Wayformer-nuPlan-7b/A13/dates/243-241/v1'
PREFIX=b'WFD1'
PAD=8192
WRAP=384
SIZE=4+32+WRAP+PAD+32+32


def need(ok):
    if not ok:
        raise ValueError('A13 transfer hold')


def sha(raw):
    need(type(raw) is bytes)
    return hashlib.sha256(raw).hexdigest()


def pin(h):
    need(type(h) is str and re.fullmatch('[a-f0-9]{64}',h) and int(h,16))
    return h


def binding(g):
    need(g.domain==DOMAIN and g.account=='thsxw' and g.truth_join is False)
    need((g.sender,g.receiver)==(243,241) and type(g.attempt) is int and g.attempt==1)
    need(type(g.expires_ns) is int and time.time_ns()<g.expires_ns)
    ids=[pin(x) for x in (g.item13_sha256,g.source_sha256,g.pair_sha256,
         g.permit243_sha256,g.permit241_sha256,g.public_sha256)]
    need(len(set(ids))==len(ids))
    return sha(json.dumps([DOMAIN,'thsxw',243,241,1,False,g.expires_ns,ids],
                          separators=(',',':')).encode())


def check_frame(packet,b,h):
    need(type(packet) is bytes and len(packet)==SIZE and sha(packet)==pin(h))
    need(packet[:36]==PREFIX+bytes.fromhex(pin(b)))
    need(packet[36+WRAP:44+WRAP]==b'Salted__')


def forward_once(registrar):
    """Separate from the four-stage relay. No repeated read after a partial send.
    The authenticated 243 exit may precede the 241 submission. No ACK wait at 243.
    """
    with registrar.consume_once(DOMAIN) as leg:
        g=leg.grant
        b=binding(g)
        packet=leg.take_ciphertext_once(SIZE,g.expires_ns)
        tx=leg.verified_exit(243)
        check_frame(packet,b,tx.wire_sha256)
        for host in (243,241):
            if host==241:
                need(binding(g)==b)
                need(leg.deliver_ciphertext_once(packet,g.expires_ns) is True)
                del packet
            receipt=tx if host==243 else leg.verified_exit(241)
            need(receipt.host==host and receipt.binding==b and receipt.eof is True)
            need(type(receipt.rc) is int and receipt.rc==0 and receipt.no_stop is True)
            need(receipt.wire_sha256==tx.wire_sha256 and receipt.wire_bytes==SIZE)
            pin(receipt.exit_sha256)
        need(binding(g)==b and leg.commit_and_readback(b,tx,receipt) is True)
    return b
