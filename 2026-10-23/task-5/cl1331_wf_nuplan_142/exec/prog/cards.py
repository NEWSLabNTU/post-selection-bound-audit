"""Permits, links and transfer cards, computed on the host that owns the receipts.

usage (both hosts, inside <root>/service, python -I -B):
    cards.py source STAGE PAIR EXPIRES_NS      sender side: link, spec, permit, card
    cards.py sink   STAGE OFFER_JSON_FILE      receiver side: permit, card
    cards.py go     STAGE GO_JSON_FILE         install the public pair for this transfer
    cards.py show   STAGE                      public key, exit record, done digest

Fixed permit fields come only from <root>/service/release.json, written by the
coordinator. Digests of earlier phases are read here from the receipts on this disk,
or, for a return, the seed digest is the one read on 142 and carried over SSH.
Output on the terminal holds digests, counts and public keys. Never an ACK or a path.
"""
import hashlib
import json
import os
import socket
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent
CODE = ROOT / 'code'
AUTH = ROOT / 'authority'
EX = HERE / 'ex'
HOST = {'newslab-server-241': '241', 'arm-a100': '142'}[socket.gethostname()]
ORDER = ('build', 'compare', 'project', 's20261006', 's20261007', 's20261008')
SEEDS = ORDER[3:]


class Refused(ValueError):
    pass


def need(ok, why):
    if not ok:
        raise Refused(why)


def digest(path):
    d = hashlib.sha256()
    with open(path, 'rb') as f:
        for b in iter(lambda: f.read(1 << 20), b''):
            d.update(b)
    return d.hexdigest()


def load(path, pin=None):
    raw = Path(path).read_bytes()
    need(pin is None or hashlib.sha256(raw).hexdigest() == pin, 'digest of ' + Path(path).name)

    def unique(items):
        need(len(dict(items)) == len(items), 'duplicate json key')
        return dict(items)
    return json.loads(raw, object_pairs_hook=unique)


def new(path, value):
    """Same bytes and same durability as phase.new."""
    with open(path, 'xb') as f:
        f.write((json.dumps(value, sort_keys=True, separators=(',', ':'), allow_nan=False) + '\n').encode())
        f.flush()
        os.fsync(f.fileno())
    fd = os.open(Path(path).parent, os.O_DIRECTORY)
    os.fsync(fd)
    os.close(fd)
    return digest(path)


def release():
    r = load(HERE / 'release.json')
    need(r['scope'] == 'Wayformer-nuPlan-7b' and r['truth_join'] is False and r['root'][HOST] == str(ROOT), 'release scope')
    need(digest(ROOT / 'inventory.json') == r['inventory_sha256'], 'release inventory')
    need(digest(AUTH / 'item13.md') == r['item13_sha256'], 'release item13')
    return r


def verb(stage, host=HOST):
    """Phase name of a transfer stage on one host."""
    out = (host == '241') == (stage == 'project')
    return ('send_' if out else 'receive_') + ('history' if stage == 'project' else stage)


def clean(name):
    need(not any(os.path.lexists(ROOT / (name + s)) for s in ('.stop', '.stop.json')), name + ' has a stop')


def done_pin(name):
    """Digest of one finished earlier phase, from the original receipt on this disk."""
    clean(name)
    path = ROOT / (name + '.done.json')
    need(path.is_file(), name + ' has no done')
    d = load(path)
    need(d['phase'] == name and d['status'] == 'PASS', name + ' is not PASS')
    return digest(path)


def pins(r, names):
    out = {}
    for name in names:
        if HOST == '142' and name in ORDER[:3]:
            out[name] = r['prior'][name]
        else:
            out[name] = done_pin(name)
            need(name not in r['prior'] or r['prior'][name] == out[name], name + ' differs from the release')
    return out


def compose(phase, prior, **more):
    r = release()
    need(phase in r['phases'][HOST], phase + ' is not in the release')
    p = dict(scope=r['scope'], phase=phase, attempt=1, owner=r['owner'], signed_at=r['signed_at'],
             item13_sha256=r['item13_sha256'], inventory_sha256=r['inventory_sha256'], truth_join=False,
             prior=prior, accepted_comparison=r['accepted_comparison'],
             required_free_bytes=r['required_free_bytes'][HOST], required_inodes=r['required_inodes'][HOST],
             release_sha256=digest(HERE / 'release.json'), **more)
    return new(AUTH / (phase + '.json'), p)


def forward_permit(phase):
    r = release()
    clean('receive_history')
    prior = pins(r, ORDER[:ORDER.index(phase)])
    return compose(phase, prior, local_history_done_sha256=done_pin('receive_history'),
                   coordinator_clearance=r['coordinator_clearance'], minimum_free_MiB=r['minimum_free_MiB'])


def acks(stage):
    """Earlier transfers finished on this host: ack files and links."""
    refs, links = {}, {}
    for k in ORDER[2:ORDER.index(stage)]:
        clean(verb(k))
        done_pin(verb(k))
        mine = ROOT / (k + '.ack')
        path = mine if mine.exists() else ROOT / (verb(k) + '.ack.json')
        a = load(path)
        need(a['stage'] == k, 'ack stage')
        refs[k] = dict(path=str(path), sha256=digest(path))
        links[k] = a['link']
    return refs, links


def project_here():
    """Local project record and its bound cache index."""
    from wfledger.history import load_cache_index
    p = load(ROOT / 'project142.json') if HOST == '142' else load(ROOT / 'project.done.json')['private']
    return p, load_cache_index(ROOT / 'cache', p['cache_sha256'])


def transfer_permit(stage, prior, link, limit):
    refs, links = acks(stage)
    links[stage] = link
    return compose(verb(stage), prior, transfer_limit_bytes={stage: limit}, transfer_links=links, transfer_acks=refs)


def card(stage, spec, permit, pin, done):
    c = dict(stage=stage, phase=verb(stage), spec=spec, permit_sha256=permit, project_pin=pin, prior_pins=done)
    new(EX / (verb(stage) + '.card.json'), c)
    return c


def source(stage, pair, expires_ns):
    import relay30
    import split
    r = release()
    prior = pins(r, ORDER[:ORDER.index(stage) + 1])
    p, ix = project_here()
    pin = split.project_pin(p, ix)
    if stage == 'project':
        members, back = split.cache_members(ix, p['cache_sha256']), None
    else:
        import receive as rx
        _, members = rx.seed_evidence(ROOT, int(stage[1:]), ix, p['cache_sha256'])
        d = load(ROOT / (stage + '.done.json'), prior[stage])
        back = dict(permit=d['permit'], access=digest(ROOT / (stage + '.access.json')), done=prior[stage])
        x = load(EX / (stage + '.exit.json'))
        need(x == dict(phase=stage, exit=0, done_sha256=prior[stage]), 'forward exit record')
    _, links = acks(stage)
    link = split.handoff_link(r['item13_sha256'], r['inventory_sha256'], stage, prior[stage], pin, members,
                              [links[k] for k in ORDER[2:ORDER.index(stage)]])
    total = sum((ROOT / n).stat().st_size for n in members)
    limit = r['transfer_limit_bytes'][stage]
    need(0 < total <= limit, 'transfer is larger than the release allows')
    spec = relay30.spec(stage, pair=pair, item13_sha256=r['item13_sha256'], inventory_sha256=r['inventory_sha256'],
                        link=link, limit_bytes=limit, files=len(members), expires_ns=int(expires_ns))
    permit = transfer_permit(stage, prior, link, limit)
    card(stage, spec, permit, pin, back)
    return dict(stage=stage, spec=spec, permit_sha256=permit, project_pin=pin, prior_pins=back,
                prior=prior, total_bytes=total)


def sink(stage, offer):
    import relay30
    r = release()
    s = relay30.validate(offer['spec'])
    need(offer['stage'] == s['stage'] == stage, 'offer stage')
    need(s['inventory_sha256'] == r['inventory_sha256'] and s['item13_sha256'] == r['item13_sha256'], 'offer identity')
    need(s['limit_bytes'] == r['transfer_limit_bytes'][stage], 'offer limit')
    before = ORDER[:ORDER.index(stage)]
    if HOST == '241':
        import split
        p, ix = project_here()
        pin = split.project_pin(p, ix)
        prior = pins(r, before)
        prior[stage] = offer['prior'][stage]
        need(offer['prior_pins']['done'] == prior[stage] and s['files'] == 2 * pin['windows'] + 4, 'offer size')
    else:
        pin = offer['project_pin']
        prior = pins(r, before + (stage,))
        need(s['files'] == pin['windows'] + 1 and offer['prior_pins'] is None, 'offer size')
        need(pin['comparison_sha256'] == r['accepted_comparison'], 'offer comparison')
    need(offer['prior'] == prior and offer['project_pin'] == pin, 'the two hosts disagree on the prefix')
    permit = transfer_permit(stage, prior, s['link'], s['limit_bytes'])
    card(stage, s, permit, pin, offer['prior_pins'])
    return dict(stage=stage, permit_sha256=permit)


def go(stage, value):
    """Published by rename, so the waiting process never sees half a file."""
    tmp = EX / (verb(stage) + '.go.part')
    out = EX / (verb(stage) + '.go.json')
    need(not os.path.lexists(out), 'go already installed')
    new(tmp, value)
    os.rename(tmp, out)
    return dict(stage=stage, go_sha256=digest(out))


def show(name):
    phase = verb(name) if name == 'project' or name.startswith('t:') else name
    phase = verb(name[2:]) if name.startswith('t:') else phase
    out = dict(phase=phase)
    for key, path in (('public', EX / (phase + '.public.json')), ('exit', EX / (phase + '.exit.json')),
                      ('drive', EX / (phase + '.drive.json')), ('chain', EX / 'chain.json')):
        out[key] = load(path) if path.is_file() else None
    p = EX / (phase + '.go.json')
    out['go'] = digest(p) if p.is_file() else None
    p = EX / (phase + '.card.json')
    out['permit'] = load(p)['permit_sha256'] if p.is_file() else None
    for s in ('access', 'done', 'stop'):
        p = ROOT / ('%s.%s.json' % (phase, s))
        out[s] = digest(p) if p.is_file() else None
    return out


def main(argv):
    os.umask(0o077)
    need(sys.flags.isolated and sys.dont_write_bytecode, 'python flags')
    sys.path.insert(0, str(CODE))
    what, stage = argv[0], argv[1]
    if what == 'source':
        out = source(stage, argv[2], argv[3])
    elif what == 'sink':
        out = sink(stage, load(argv[2]))
    elif what == 'go':
        out = go(stage, load(argv[2]))
    elif what == 'show':
        out = show(stage)
    else:
        raise Refused('unknown command')
    print('JSON ' + json.dumps(out, sort_keys=True))


if __name__ == '__main__':
    main(sys.argv[1:])
