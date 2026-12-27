"""The `service` object of ends13.enter241 / enter142, one per transfer process.

241 start (tmux, CUDA_VISIBLE_DEVICES='', bound interpreter):
    python -I -B <root>/service/svc.py STAGE
142 starts through phase142.py, which owns permit, lock and STOP there.

Public keys: written once to service/ex/<phase>.public.json, read by the PC over each
host's own SSH session. The PC writes back <phase>.go.json with both public records,
the pair digest and both permit digests. Both records are recomputed here.
Private keys stay inside the channel30 Offer in this process.
"""
import hashlib
import json
import os
import resource
import sys
import time
import traceback
from pathlib import Path
from types import SimpleNamespace

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent
if str(HERE) not in sys.path:
    sys.path.insert(0, str(HERE))
import cards
import drive
from cards import EX, HOST, ORDER, digest, load, need, new


class Opens:
    """Every file this process opens, as a set. Evidence for W5, never a gate."""

    def __init__(self):
        self.names = set()
        self.off = False
        sys.addaudithook(self.hook)

    def hook(self, event, args):
        if event == 'open' and not self.off and args and not isinstance(args[0], int) and args[0] is not None:
            self.names.add(os.fsdecode(args[0]))

    def save(self, phase):
        names = sorted(self.names)
        self.off = True
        new(EX / (phase + '.opens.json'), dict(phase=phase, host=HOST, h5py_loaded='h5py' in sys.modules, paths=names))


def frames(exc):
    """Where it failed. Type, file and line only, never values."""
    out = []
    while exc is not None:
        tb = traceback.extract_tb(exc.__traceback__)
        note = str(exc) if isinstance(exc, (cards.Refused, drive.DriveHold)) else ''
        out.append('%s %s @ %s' % (type(exc).__name__, note, ' < '.join('%s:%s' % (Path(f.filename).name, f.lineno) for f in reversed(tb[-6:]))))
        exc = exc.__cause__ or exc.__context__
    return out


class Service:
    def __init__(self, card, label):
        self.card, self.label = card, label
        self.phase = card['phase']
        self.spec = card['spec']
        self.cancel = EX / (self.phase + '.cancel')
        self.public = None
        self.granted = False
        self.pipes = ()

    def publish_public_once(self, public):
        need(self.public is None, 'public key already published')
        self.public = json.loads(json.dumps(public))
        path = EX / (self.phase + '.public.json')
        new(path, self.public)
        return load(path) == self.public

    def wait_go(self):
        path = EX / (self.phase + '.go.json')
        while not path.is_file():
            need(time.time_ns() < self.spec['expires_ns'], 'no public pair before the deadline')
            need(not os.path.lexists(self.cancel), 'cancelled on this host')
            time.sleep(0.2)
        return load(path)

    def rows(self):
        """(phase, host, inventory, done) of the prefix, read again from the receipts now."""
        import split
        prior = cards.pins(cards.release(), ORDER[:ORDER.index(self.spec['stage'])])
        return tuple((k, split.PHASE_HOST[k], self.spec['inventory_sha256'], prior[k]) for k in prior)

    def verified_transfer_for_this_process(self):
        import relay30
        need(not self.granted and self.public is not None, 'one grant per process')
        self.granted = True
        go = self.wait_go()
        spec, stage = self.spec, self.spec['stage']
        need(set(go) == {'stage', 'public', 'pair_sha256', 'permit_pins'} and go['stage'] == stage, 'go form')
        need(go['public'][HOST] == self.public, 'go carries another key for this host')
        tag = relay30.pair_sha(spec, go['public']['241'], go['public']['142'])
        need(tag == go['pair_sha256'], 'pair digest')
        need(go['permit_pins'][HOST] == self.card['permit_sha256'], 'go names another permit')
        peer = '142' if HOST == '241' else '241'
        base = drive.base_for(self.label, tag)
        tx = drive.DriveTx(base, HOST, spec['expires_ns'], self.cancel)
        rx = drive.DriveRx(base, peer, spec['expires_ns'], self.cancel)
        self.pipes = (tx, rx)
        g = SimpleNamespace(phase=self.phase, inventory=spec['inventory_sha256'], permit=self.card['permit_sha256'],
                            permit_pins=go['permit_pins'], prior_pins=self.card['prior_pins'],
                            peer_public=go['public'][peer], pair_sha256=tag, authenticated_rows=self.rows(), rx=rx, tx=tx)
        if HOST == '142':
            g.project_pin = self.project_pin()
            if stage != 'project':
                x = load(EX / (stage + '.exit.json'))
                need(x['phase'] == stage, 'forward exit record')
                g.forward_exit = x['exit']
                g.no_stop = not any(os.path.lexists(ROOT / (stage + s)) for s in ('.stop', '.stop.json'))
                g.forward_done_sha256 = digest(ROOT / (stage + '.done.json'))
        return g

    def project_pin(self):
        """History: the pin read on 241 and carried over SSH. Returns: rebuilt from the local cache."""
        if self.spec['stage'] == 'project':
            return self.card['project_pin']
        import split
        p, ix = cards.project_here()
        pin = split.project_pin(p, ix)
        need(pin == self.card['project_pin'], 'project pin changed')
        return pin

    # 142 only, called by ends13.enter142
    def persist_closure_and_readback(self, stage, raw):
        need(stage == self.spec['stage'] and type(raw) is bytes, 'closure stage')
        path = ROOT / (self.phase + '.transport.json')
        with open(path, 'xb') as f:
            f.write(raw)
            f.flush()
            os.fsync(f.fileno())
        return path.read_bytes()

    def commit_private(self, stage, ack, closure):
        path = ROOT / (self.phase + '.ack.json')
        new(path, ack)
        need(stage == self.spec['stage'] and load(path) == ack, 'ack readback')
        need(digest(path) == closure['ack_sha256'], 'ack digest')
        return True

    def record(self):
        """Counts of the drive pipe for the timing table."""
        if self.pipes:
            new(EX / (self.phase + '.drive.json'),
                {k: {n: round(v, 3) if isinstance(v, float) else v for n, v in p.stats.items()}
                 for k, p in zip(('tx', 'rx'), self.pipes)})


def finish(phase, code, started, opens=None, service=None):
    """True exit record. The next step reads this file, not a guess."""
    done = ROOT / (phase + '.done.json')
    if service is not None:
        service.record()
    if opens is not None:
        opens.save(phase)
    new(EX / (phase + '.time.json'), dict(phase=phase, started=started, ended=time.time(), seconds=round(time.time() - started, 1)))
    new(EX / (phase + '.exit.json'), dict(phase=phase, exit=code, done_sha256=digest(done) if done.is_file() else None))


def main241(stage):
    os.umask(0o077)
    resource.setrlimit(resource.RLIMIT_CORE, (0, 0))
    started = time.time()
    need(HOST == '241' and sys.flags.isolated and sys.dont_write_bytecode, 'python flags or host')
    r = cards.release()
    c = load(EX / (cards.verb(stage) + '.card.json'))
    need(digest(cards.AUTH / (c['phase'] + '.json')) == c['permit_sha256'], 'permit differs from the card')
    # Whole bound tree before any import from it, as bootstrap241 asks.
    for rel, h in load(ROOT / 'inventory.json', r['inventory_sha256'])['241']['sources'].items():
        need(digest(cards.CODE / rel) == h, 'source ' + rel)
    opens = Opens()
    sys.path.insert(0, str(cards.CODE))
    code, service = 3, Service(c, r['drive_label'])
    try:
        import ends13
        import phase
        from wfsvc import bootstrap241
        ends13.enter241(bootstrap241, phase, service, c['spec'])
    except SystemExit as e:
        code = e.code
        if code:
            print('\n'.join(frames(e)), flush=True)
    except BaseException as e:
        print('\n'.join(frames(e)), flush=True)
    finish(c['phase'], code, started, opens, service)
    print('EXIT %s %s' % (c['phase'], code), flush=True)
    return code


if __name__ == '__main__':
    sys.exit(main241(sys.argv[1]))
