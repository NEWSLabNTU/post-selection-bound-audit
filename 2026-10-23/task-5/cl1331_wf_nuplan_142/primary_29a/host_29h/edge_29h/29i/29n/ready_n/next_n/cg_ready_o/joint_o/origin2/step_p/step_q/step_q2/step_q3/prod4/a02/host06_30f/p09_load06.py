"""Protected host, P09 first development member only. No CLI or action on import.

The independent launcher authenticates mount06 and the current role. Inputs
below stay in that role. Only the already pinned software owner may use
read_program. Do not send an image, closure, descriptor or plan through spawn.
"""
import hashlib
import os
import sys
from threading import Lock
from types import ModuleType

FIRST = 20261006
PROGRAM = 'c1090301b954b08bef4f7a480372a53a906bd7159da579d506b7fc01471d1765'
LINK = '7bf593e9c1fb8a652b02827d0ce2d5fee70362178ac11af1bdeff139641226d2'
CATALOG = '8d33364cbc553ba9e7b408b49133f13c0b0061352dc6382feea8c12e1e782f02'
_NAME = 'p09_load06'
_ACTIVATION = Lock()
_TAKE = Lock()
_CHILD = None


def _require(ok, context):
    if not ok:
        raise ValueError(context)


def _pinned(raw, pin):
    _require(type(raw) is bytes and hashlib.sha256(raw).hexdigest() == pin, 'software identity')


def _module(name, raw, pin):
    _pinned(raw, pin)
    mod = ModuleType(name)
    exec(compile(raw, name + '.py', 'exec', dont_inherit=True), vars(mod))
    return mod


def read_program(*, installation, index, host_bytes, link_bytes):
    """Original program software owner only, separate from the measured roles."""
    link = _module('link_q5', link_bytes, LINK)
    return link.read_program(installation=installation, index=index, host_bytes=host_bytes)


def _current(role, *, program_bytes, link_bytes, catalog, runtime, installation,
             peer_receipt, identities, approved, actual, index, files, route_bytes,
             independent, attest_loaded, attest_origins, process, original_code, review_bytes):
    """Arguments are the existing Q7 image, plus the Q7 module bytes.

    Host activation reports the actual PID, UID, role and runtime directly to
    attest_loaded. Route binding reports module origins in the same process to
    attest_origins. Both are real independent checks, never locally inferred.
    process is the independent channel tuple for this specific parent or child.
    """
    _require(_ACTIVATION.acquire(False), 'used interpreter')
    _require(__name__ == _NAME and getattr(sys.modules.get(_NAME), 'loader06', None)
             is loader06, 'unbound loader')
    _pinned(catalog, CATALOG)
    q7 = _module('program_q7', program_bytes, PROGRAM)
    return q7.activate(role=role, runtime=runtime, installation=installation,
        peer_receipt=peer_receipt, identities=identities, approved=approved, actual=actual,
        link_bytes=link_bytes, index=index, files=files, route_bytes=route_bytes,
        independent=independent, attest_loaded=attest_loaded, attest_origins=attest_origins,
        process=process, original_code=original_code, review_bytes=review_bytes, catalog=catalog)


def source06(*, image, batch, custody, witness, lease):
    """Retain this source object for prepare and accept. Never rerun preparation."""
    role = _current('source', **image)
    return role.source(batch=batch, custody=custody, witness=witness, lease=lease)


def deliver06(source, *, pid, proof, entry, token, key, root, child_ids, seconds, publish):
    """Only at the original first transfer event. No following member is started."""
    return source.transfer(FIRST, pid=pid, proof=proof, entry=entry, token=token,
        key=key, root=root, child_ids=child_ids, seconds=seconds, publish=publish)


def holder06(*, image, control, lease):
    """The original service keeps the returned desk local for its three RPC methods."""
    role = _current('holder', **image)
    return role.holder(FIRST, control=control, lease=lease)


def _parent_args(role, *, plan, watch, lifetime, grace, prepared, prior, accepted):
    return role.parent(plan, FIRST, loader=loader06, watch=watch, lifetime=lifetime,
                       grace=grace, prepared=prepared, prior=prior, accepted=accepted)


def parent06(*, image, supply):
    """Use only in the authenticated parent. Build its own Plan after activation."""
    _require(callable(supply), 'parent provider')
    role = _current('parent', **image)
    return _parent_args(role, **supply(FIRST))


def arm_child06(*, image, supply):
    """Trusted fresh child hook BEFORE resolving bounded_q.Member and the target.

    Install the original graph here. Leave all member-specific inputs for the
    later call from the existing isolated _boot. No fit or second spawn here.
    """
    global _CHILD
    _require(callable(supply), 'child provider')
    role = _current('child', **image)
    _CHILD = (os.getpid(), role, supply)


def _child_args(role, *, plan, binding_bytes, proof, provider, witness, take,
                journal, authority, receive_seconds):
    return role.child_fields(plan, FIRST, binding_bytes=binding_bytes, proof=proof,
        provider=provider, witness=witness, take=take, journal=journal,
        authority=authority, receive_seconds=receive_seconds)


def loader06(seed):
    """Module-level function passed by name to the existing CL812 _boot."""
    global _CHILD
    _require(_TAKE.acquire(False), 'spent loader')
    current, _CHILD = _CHILD, None
    _require(type(seed) is int and seed == FIRST and current is not None
             and current[0] == os.getpid(), 'wrong member or process')
    _, role, supply = current
    return _child_args(role, **supply(seed))
