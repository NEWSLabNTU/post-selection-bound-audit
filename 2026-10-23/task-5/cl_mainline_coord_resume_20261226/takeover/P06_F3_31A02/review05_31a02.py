"""Independent coordinator readback, solely inside the verified 06 holder domain.

Inputs are existing authenticated records, not assertions collected from a CLI.
No issuance, log, data access, new grant, or second read of the purpose file.
"""
from datetime import datetime, timezone
from hashlib import sha256
import json
import os
from pathlib import PurePosixPath
import socket
import stat
import sys
from types import ModuleType

PLAN = '291d9d0d657f4d10c484b7fc323695c7e056d294e4c356cf1c5e444d6cf9653d'
PINS = {
    "answer": "e24fdc478642c1d151f7870a5281508576990d3ed0e6349e59f40ce5e85f8efe",
    "application": "54e772fa58ee0659a960cce9da6b4834269f9a919fe545ad84de738e55668cd7",
    "decision": "07d1611ed60031e1245db90279a8fe86920b49f7738d52ac9e801b412c1c8e61",
    "signature": "52a2caa2770be117925fd28730f5219f57bf379c5bcc386b801bd0bade151258",
    "signature_receipt": "bfd8acc3b4d236d53c9af7da1ea8e5d8dc493968e7c897537da11226d1f4500f",
    "common": "26b6cd53f62f0338f41668a4da7526b055c24b6fc907240e8dff84dce12211aa",
    "entry": "c39daa521e56ec60bbe9971de8a36648903873620bd66ecc8190868e0a8232a2"
}
PREP = '3b9a5b75dfbc204d674a0447a0eb4564193a2858aad5cbf6fb7fa107541554d8'
HOST = 'newslab-server-241'
MAKER = 'MTR nuPlan 118 原岗'
REVIEWER = '主线统筹'
SCOPE = {'purpose':'minimum_usability_gate','split':'dev','seed':20261008,
         'windows':795,'uses':1,'step':'05_s08_f3'}


class Stop(ValueError):
    """Administrative reason without the private values."""


def check(ok, reason):
    if not ok:
        raise Stop(reason)


def hash_of(b):
    check(type(b) is bytes and len(b) > 0, 'raw source')
    return sha256(b).hexdigest()


def iso(s):
    check(type(s) is str, 'timestamp')
    t = datetime.fromisoformat(s)
    check(t.utcoffset() is not None, 'time zone')
    return t


def clock():
    return datetime.now(timezone.utc)


def site():
    check(sys.platform == 'linux', 'platform')
    return socket.gethostname().partition('.')[0]


def pairs(items):
    d = dict(items)
    check(len(d) == len(items), 'duplicate field')
    return d


def reject_constant(_):
    raise Stop('nonfinite')


def encode(d):
    return (json.dumps(d, ensure_ascii=False, separators=(',',':'), sort_keys=True,
                       allow_nan=False) + '\n').encode('utf-8')


def source(name, data):
    check(name in ('common', 'entry') and hash_of(data) == PINS[name], 'program')
    m = ModuleType('review_' + name)
    exec(compile(data, name + '.py', 'exec', dont_inherit=True), vars(m))
    return m


def inputs(d, evidence, original_projection):
    check(type(d) is dict and set(d) == set(SCOPE) | set(
        'owner host order_id order_sha256 registration_path gate_path existing_sha256 '
        'approved_at accepted_at valid_from valid_until unused exclusive'.split()), 'fields')
    check(encode(d) == original_projection, 'custody projection')
    check(encode({k:d[k] for k in SCOPE}) == encode(SCOPE), 'scope')
    check(type(evidence) is dict and set(evidence) == set(PINS) | {'order'}, 'roles')
    for k, pin in PINS.items():
        check(hash_of(evidence[k]) == pin, 'source.' + k)
    forbidden = {PLAN, PREP, *PINS.values()}
    check(hash_of(evidence['order']) == d['order_sha256']
          and d['order_sha256'] not in forbidden, 'dispatch')
    check(all(type(d[k]) is str and d[k].strip() and d[k].isprintable()
              for k in ('owner','order_id')) and d['owner'] not in (MAKER,REVIEWER), 'actors')
    check(d['unused'] is True and d['exclusive'] is True, 'live state')
    check(d['host'] == HOST == site(), 'site')
    check(d['gate_path'] != d['registration_path'], 'objects')
    for k in ('gate_path','registration_path'):
        p = PurePosixPath(d[k])
        check(p.root == '/' and p.name and '..' not in p.parts and str(p) == d[k]
              and d[k].isprintable(), 'location')
    return forbidden | {d['order_sha256']}


def _review(packet, d, evidence):
    raw, file_id, projection = packet
    blocked = inputs(d, evidence, projection)
    h = hash_of(raw)
    check(h not in blocked, 'wrong object')
    existing = d['existing_sha256']
    if existing is not None:
        check(h == existing, 'existing pin')
    row = json.loads(raw.decode('utf-8'), object_pairs_hook=pairs, parse_constant=reject_constant)
    check(type(row) is dict, 'format')
    expected = {**SCOPE, 'registration_sha256':PLAN, 'registration_path':d['registration_path'],
                'phrase':'DEV-UNBLIND:{}:{}'.format(SCOPE['purpose'], PLAN),
                'draft':False, 'owner':d['owner'], 'application_sha256':PINS['application'],
                'decision_sha256':PINS['decision'], 'signature_a_sha256':PINS['signature'],
                'signature_receipt_sha256':PINS['signature_receipt'], 'prepared_by':MAKER}
    for k in ('approved_at','accepted_at','valid_from','valid_until','order_id','order_sha256','host'):
        expected[k] = d[k]
    for k in ('purpose','seed','registration_path','registration_sha256','phrase','draft',
              'owner','signature_source','recorded_at'):
        check(k in row, 'missing.' + k)
    for k, v in expected.items():
        if k in row:
            check(type(row[k]) is type(v) and row[k] == v, 'value.' + k)
    recorded = iso(row['recorded_at'])
    approved, accepted, start, end = (iso(d[k]) for k in
        ('approved_at','accepted_at','valid_from','valid_until'))
    check(approved <= accepted and start <= accepted and approved <= recorded
          and start <= recorded, 'effective')
    if existing is None:
        check(accepted <= recorded, 'creation time')
        expected.update(signature_source=PINS['answer'], recorded_at=row['recorded_at'])
        check(encode(expected) == raw, 'new readback')
    else:
        # Same-order provenance of pre-existing bytes is authenticated by the
        # coordinator's original full-file pin, not by this textual source field.
        src = row['signature_source']
        check(type(src) is str and src.strip(), 'prior source')
        if len(src) == 64 and set(src) <= set('0123456789abcdefABCDEF'):
            check(src.lower() == PINS['answer'], 'prior answer')
    original = source('common', evidence['common'])
    original.guard_path(d['gate_path'])
    original.guard_path(d['registration_path'])
    status = original.check_split('dev', SCOPE['purpose'], row)
    check(status == {'purpose':SCOPE['purpose'],'split':'dev','unlocked':True,
                     'registration_sha256':PLAN}, 'registration')
    entry = source('entry', evidence['entry'])
    st = os.stat(d['gate_path'], follow_symlinks=False)
    check(stat.S_ISREG(st.st_mode) and st.st_nlink == 1 and st.st_size == len(raw)
          and (st.st_dev,st.st_ino,st.st_size,st.st_mtime_ns,st.st_ctime_ns) == file_id, 'identity')
    t = clock()
    check(accepted <= t < end and recorded <= t, 'current window')
    return entry.checked_reference({'path':d['gate_path'], 'sha256':h})


def review(packet, *, desk, evidence):
    """Coordinator only. Receive an independent live projection and original sources."""
    try:
        return _review(packet, desk, evidence)
    except Stop:
        raise
    except Exception:
        raise Stop('review stopped, retain original state') from None


if __name__ == '__main__':
    raise SystemExit('Private process only')
