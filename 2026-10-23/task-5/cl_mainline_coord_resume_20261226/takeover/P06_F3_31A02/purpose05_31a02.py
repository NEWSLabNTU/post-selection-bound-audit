"""05_s08_f3 only. Load by pinned bytes inside the original private holder process.

No terminal interface. The two independent live projections must come from the
authenticated order, through the existing holder and coordinator channels.
This module cannot authenticate either human or turn an approval into a dispatch.
Only the independent reviewer returns a reference. No log or business input.
"""
import hashlib
import json
import os
import socket
import stat
import sys
from datetime import datetime, timezone
from pathlib import PurePosixPath
from types import ModuleType

PLAN = '291d9d0d657f4d10c484b7fc323695c7e056d294e4c356cf1c5e444d6cf9653d'
PINS = {
    "answer": "e24fdc478642c1d151f7870a5281508576990d3ed0e6349e59f40ce5e85f8efe",
    "application": "54e772fa58ee0659a960cce9da6b4834269f9a919fe545ad84de738e55668cd7",
    "common": "26b6cd53f62f0338f41668a4da7526b055c24b6fc907240e8dff84dce12211aa",
    "decision": "07d1611ed60031e1245db90279a8fe86920b49f7738d52ac9e801b412c1c8e61",
    "entry": "c39daa521e56ec60bbe9971de8a36648903873620bd66ecc8190868e0a8232a2",
    "signature": "52a2caa2770be117925fd28730f5219f57bf379c5bcc386b801bd0bade151258",
    "signature_receipt": "bfd8acc3b4d236d53c9af7da1ea8e5d8dc493968e7c897537da11226d1f4500f"
}
PREP = '3b9a5b75dfbc204d674a0447a0eb4564193a2858aad5cbf6fb7fa107541554d8'
HOST = 'newslab-server-241'
MAKER = 'MTR nuPlan 118 原岗'
REVIEWER = '主线统筹'
SCOPE = dict(step='05_s08_f3', seed=20261008, split='dev',
             purpose='minimum_usability_gate', windows=795, uses=1)
FIELDS = set(SCOPE) | set(
    'order_id order_sha256 owner approved_at accepted_at valid_from valid_until '
    'host registration_path gate_path existing_sha256 unused exclusive'.split())


class Hold(ValueError):
    """Stable administrative reason only, never include private values."""


def need(ok, reason):
    if not ok:
        raise Hold(reason)


def digest(raw):
    need(type(raw) is bytes and raw, 'empty bytes')
    return hashlib.sha256(raw).hexdigest()


def canonical(row):
    return (json.dumps(row, sort_keys=True, ensure_ascii=False, allow_nan=False,
                       separators=(',', ':')) + '\n').encode('utf-8')


def moment(value):
    need(type(value) is str, 'time field')
    stamp = datetime.fromisoformat(value)
    need(stamp.utcoffset() is not None, 'offset')
    return stamp


def now():
    return datetime.now(timezone.utc)


def local_host():
    need(sys.platform == 'linux', 'platform')
    return socket.gethostname().split('.')[0]


def current(x, stamp):
    a, b, c, d = (moment(x[k]) for k in ('approved_at','accepted_at','valid_from','valid_until'))
    need(a <= b <= stamp and c <= b and stamp < d, 'time window')


def absolute(s):
    need(type(s) is str and s.isprintable(), 'path')
    p = PurePosixPath(s)
    need(p.root == '/' and p.name and str(p) == s and '..' not in p.parts, 'path')
    return p


def checked_module(key, raw):
    need(key in ('common','entry') and digest(raw) == PINS[key], 'consumer source')
    mod = ModuleType('checked_' + key)
    exec(compile(raw, key + '.py', 'exec', dont_inherit=True), vars(mod))
    return mod


def authenticate_inputs(evidence, holder, desk):
    # Authenticated projections bind this one order. They are not templates to sign.
    need(type(holder) is dict and type(desk) is dict and holder is not desk
         and set(holder) == set(desk) == FIELDS, 'two projections')
    need(canonical(holder) == canonical(desk), 'independent fields')
    x = dict(holder)
    need(canonical({k:x[k] for k in SCOPE}) == canonical(SCOPE), 'scope')
    need(x['unused'] is True and x['exclusive'] is True, 'use state')
    need(all(type(x[k]) is str and x[k].strip() and x[k].isprintable()
             for k in ('owner','order_id')), 'actor or order')
    need(x['owner'] not in (MAKER, REVIEWER), 'decision role')
    need(type(evidence) is dict and set(evidence) == set(PINS) | {'order'}, 'evidence roles')
    for k, expected in PINS.items():
        need(digest(evidence[k]) == expected, 'evidence.' + k)
    blocked = {PLAN, PREP, *PINS.values()}
    order_pin = digest(evidence['order'])
    need(order_pin == x['order_sha256'] and order_pin not in blocked, 'live order')
    old = x['existing_sha256']
    need(old is None or (type(old) is str and len(old) == 64 and old != '0'*64
         and not (set(old) - set('0123456789abcdef')) and old not in blocked | {order_pin}),
         'existing identity')
    need(x['host'] == HOST == local_host(), 'site')
    current(x, now())
    plan = absolute(x['registration_path'])
    target = absolute(x['gate_path'])
    need(plan != target, 'separate objects')
    common = checked_module('common', evidence['common'])
    common.guard_path(str(plan))
    common.guard_path(str(target))
    return x, common


def new_bytes(x, stamp):
    # Never read, edit or complete a draft. Only for the authenticated new-file branch.
    return canonical(dict(
        **SCOPE, registration_path=x['registration_path'], registration_sha256=PLAN,
        phrase='DEV-UNBLIND:%s:%s' % (SCOPE['purpose'], PLAN), draft=False,
        owner=x['owner'], signature_source=PINS['answer'], application_sha256=PINS['application'],
        decision_sha256=PINS['decision'], signature_a_sha256=PINS['signature'],
        signature_receipt_sha256=PINS['signature_receipt'], prepared_by=MAKER,
        order_id=x['order_id'], order_sha256=x['order_sha256'], host=x['host'],
        approved_at=x['approved_at'], accepted_at=x['accepted_at'], valid_from=x['valid_from'],
        valid_until=x['valid_until'], recorded_at=stamp.isoformat()))


def original_gate(common, row):
    r = common.check_split('dev', SCOPE['purpose'], row)
    need(r == dict(split='dev', purpose=SCOPE['purpose'], unlocked=True,
                   registration_sha256=PLAN), 'registration gate')


def identity(s):
    return (s.st_dev, s.st_ino, s.st_size, s.st_mtime_ns, s.st_ctime_ns)


def checked_stat(parent, filename, fd):
    st = os.fstat(fd)
    link = os.stat(filename, dir_fd=parent, follow_symlinks=False)
    need(stat.S_ISREG(st.st_mode) and st.st_nlink == 1 and identity(st) == identity(link),
         'private file identity')
    return identity(st)


def take_once(path, payload):
    # The holder already controls the approved private directory. Never create it.
    # No retry, name discovery, replacement, deletion, or read-on-EEXIST fallback.
    p = absolute(path)
    name = p.name
    need(os.path.realpath(str(p.parent), strict=True) == str(p.parent), 'private parent')
    directory = os.open(str(p.parent), os.O_DIRECTORY | os.O_RDONLY | os.O_CLOEXEC | os.O_NOFOLLOW)
    try:
        flags = os.O_CLOEXEC | os.O_NOFOLLOW | os.O_NONBLOCK
        if payload is None:
            flags |= os.O_RDONLY
            prior = os.stat(name, dir_fd=directory, follow_symlinks=False)
            need(stat.S_ISREG(prior.st_mode) and prior.st_nlink == 1, 'existing file')
        else:
            flags |= os.O_RDWR | os.O_CREAT | os.O_EXCL
        fd = os.open(name, flags, 0o600, dir_fd=directory)
        try:
            if payload is not None:
                need(os.write(fd, payload) == len(payload), 'short write')
                os.fsync(fd)
                os.fsync(directory)
                os.lseek(fd, 0, os.SEEK_SET)
            before = checked_stat(directory, name, fd)
            if payload is None:
                need(before == identity(prior), 'existing changed')
            with os.fdopen(fd, 'rb', closefd=False) as stream:
                raw = stream.read()
            need(len(raw) == before[2] and checked_stat(directory, name, fd) == before,
                 'unstable bytes')
            need(payload is None or raw == payload, 'write readback')
            return raw, before
        finally:
            os.close(fd)
    finally:
        os.close(directory)


def issue(evidence, *, holder, desk):
    """Retain the returned tuple in the protected process, never send it to SSH/stdout."""
    try:
        x, common = authenticate_inputs(evidence, holder, desk)
        old = x['existing_sha256']
        payload = None
        if old is None:
            stamp = now()
            current(x, stamp)
            payload = new_bytes(x, stamp)
            original_gate(common, json.loads(payload))
        current(x, now())
        raw, file_id = take_once(x['gate_path'], payload)
        if old is not None:
            need(digest(raw) == old, 'existing digest')
        return raw, file_id, canonical(x)
    except Hold:
        raise
    except Exception:
        raise Hold('issue stopped, retain original state') from None


if __name__ == '__main__':
    raise SystemExit('Private process only')
