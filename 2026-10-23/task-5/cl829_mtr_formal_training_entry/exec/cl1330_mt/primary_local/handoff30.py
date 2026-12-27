"""Offline join of already delivered administrative receipts. No site or scoring access.

Supply the owner's accepted digest and each independent collection's tag, stdout
and status digests. Never use pending observations as a terminal receipt.
"""
import hashlib
import json
import re
import sys
from pathlib import Path
from types import ModuleType, SimpleNamespace

MT = Path(__file__).resolve().parents[1]
P = MT.parents[2] / 'cl1330_keyan10/mt/primary30'
CODE = {
    'receive_s07': '36d6ed28a078af9ffd5d7113cfcda27e80e57705a9aad51d641b4f9375cdc06e',
    'receive_s08': 'f147d5e56bae562e0787395dd2af354f1552d6372a20568fa84813be32ad2941',
    'high_order_index': '544b4d786b0fe66f6effa829f27d58c6f4210c8e164442b0688da0a0ab3e7628',
    'after08': '2169010be4d04c4be321f70f72044999bba3c40a9556d1286fdd57e83c19d778',
}
HIGH06 = '0ce8f9c054010a1bd930ce7c625985f1c409ac127b57dae03251544241fae0ec'
ROLES = {'formal': 'O', 'certificate': 'O_CERT'}
COUNTS = (5858, 3150786, 148468)


def need(ok):
    if not ok:
        raise ValueError('incomplete or inconsistent MTR handoff')


def digest(b):
    return hashlib.sha256(b).hexdigest()


def checked(p, pin):
    raw = p.read_bytes()
    need(digest(raw) == pin)
    return raw


def load(name):
    p = P / (name + '.py')
    mod = ModuleType(name)
    mod.__file__ = str(p)
    exec(compile(checked(p, CODE[name]), str(p), 'exec'), mod.__dict__)
    return mod


def order(seed, tag, stdout, status):
    """Only local output of the bound independent S07/S08 collect route."""
    need(seed in ('07', '08') and re.fullmatch('[a-z0-9_]+', tag))
    receiver = load('receive_s' + seed)
    accepted = receiver.verify(tag, stdout, status)
    path = MT / 'link08prod' / f'order139s{seed}_collect{seed}_{tag}.out'
    raw = checked(path, stdout)
    index = load('high_order_index')
    projected = index.project(seed, raw, stdout, accepted)
    starts = {}
    for line in raw.decode().splitlines():
        if not line.startswith(('formal START ', 'certificate START ')):
            continue
        role, _, pin, data = line.split(' ', 3)
        obj = json.loads(data)
        need(role not in starts and digest(index.wire(obj)) == pin == accepted['arms'][role]['start'])
        starts[role] = obj['proof']
    need(set(starts) == set(ROLES))
    if seed == '07':
        need(set(projected['nss']) == set(ROLES))
        for role in ROLES:
            kind, sha = projected['nss'][role]
            need(kind in ('mapped_validated', 'unmapped_source_validated'))
            need(re.fullmatch('[0-9a-f]{64}', sha))
    return projected, starts


def join(terminal, receipts):
    """Pair the return digest with the actual 08 CLOSED.json, never its PC wrapper."""
    index = load('high_order_index')
    origins = json.loads(checked(MT / 'receive08/origins.json', index.FEED))
    need(terminal['state'] == 'ADMIN_CLOSED' and terminal['exit'] == 0)
    need(terminal['release'] is False and terminal['production_only'] is True)
    need(terminal['science07'] == 'NOT_ACCEPTED' and terminal['common'] == 'UNRESOLVED')
    need(terminal['prior07'] == origins['07']['receipt'] and origins['07']['exception'] == '07B')
    need(terminal['prior07_C_exit'] == origins['07']['C_exit'] == 1)
    need(terminal['prior07_C_end'] == origins['07']['C_end'] == 'UNKNOWN')
    need(origins['07']['C_original_readback'] is False)
    need(set(receipts) == {'07', '08'})
    out = {}
    for s in ('06', '07', '08'):
        if s == '06':
            z = json.loads(checked(P.parents[1] / 'records/primary30_high06.json', HIGH06))
        else:
            z, starts = receipts[s]
            for role in ROLES:
                proof = starts[role]
                if proof['c_phase'] == 'returned':
                    need(proof['return_digest'] == terminal['closed'])
                    if s == '07':
                        need(proof['s08'] == 'released')
                else:
                    need(proof['c_phase'] == 'active' and 'return_digest' not in proof)
                    need((s == '08' and role == 'formal') or (s == '07' and proof['s08'] == 'between'))
            if s == '07':
                need(z['original_C_exit'] == 1 and z['original_C_end'] == 'UNKNOWN')
        need(z['seed'] == int('202610' + s) and z['grant'] == index.GRANTS[s][1])
        need(z['feed'] == index.FEED and z['training'] == origins['c' + s]['closed'])
        need(z['epoch'] == 40 and z['precision'] == 'highest' and z['release'] is False)
        need(z['O']['pins']['LEDGER.jsonl'] != z['O_CERT']['pins']['LEDGER.jsonl'])
        # The old 07B source covers both arms, with no invented C readback.
        main = {r: (terminal['arms'][r]['receipt'] if s == '08' else origins[s]['receipt'])
                for r in ROLES}
        out[s] = dict(order=z, main=main)
    return dict(seeds=out, closed08=terminal['closed'], prior07=terminal['prior07'],
                exception='07B', C07_exit=1, C07_end='UNKNOWN', release=False, read_permit=False)


def receive(accepted08, s07, s08):
    """s07 and s08 are (tag, stdout_sha256, status_sha256) from the custodian."""
    terminal = load('after08').passed08(accepted08)
    result = join(terminal, {'07': order('07', *s07), '08': order('08', *s08)})
    result['accepted08'] = accepted08
    return result


def binding(bundle, bundle_sha, seed, common_index):
    """For staged.seed_stage only. The authorized parent binds the common index separately."""
    need(digest(load('high_order_index').wire(bundle)) == bundle_sha)
    need(bundle['release'] is False and bundle['read_permit'] is False)
    need(seed in (20261006, 20261007, 20261008) and re.fullmatch('[a-f0-9]{64}', common_index))
    item = bundle['seeds'][str(seed)[-2:]]
    z = item['order']
    need(z['seed'] == seed)
    return SimpleNamespace(seed=seed, counts=COUNTS, index=common_index,
                           F=item['main']['formal'], C=item['main']['certificate'],
                           O=z['O']['closed'], O_CERT=z['O_CERT']['closed'])


if __name__ == '__main__':
    accepted, tag7, out7, rc7, tag8, out8, rc8 = sys.argv[1:]
    result = receive(accepted, (tag7, out7, rc7), (tag8, out8, rc8))
    sys.stdout.buffer.write(load('high_order_index').wire(result))
