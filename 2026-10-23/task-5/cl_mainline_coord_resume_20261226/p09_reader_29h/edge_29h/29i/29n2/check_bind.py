"""Only the new three-port projection. No service or credential access."""
from dataclasses import replace
from multiprocessing import get_context
import os
from pathlib import Path
import sys

HERE = Path(__file__).resolve().parent
OUT = HERE / 'records'
sys.path[:0] = [str(HERE), str(HERE.parent / '29n'), str(HERE.parent / '29l')]
import check_layers as toy
import bind29n2 as adapter
from mutex29j import Mutex

check, send, recv = toy.check, toy.send, toy.recv
relay, files = adapter.relay, toy.file29


def writer(case, ch):
    toy.OUT = OUT
    session = toy.SyntheticSession(case, ch)
    send(ch, 'peer', os.getpid(), 'toy-launch-' + case)
    if recv(ch) != ['start']:
        raise ValueError('start')
    lease = session.reserve(session.order)
    session.writer.begin(session.auth)
    session.push(toy.KEY, session.predictions, session.array((30,2),9), True,
                 mask30=session.array((30,),30), reason=None)
    try:
        result = session.parent_path(toy.RemoteReader(ch))
    finally:
        lease.release()
    dictionary = adapter.project_parent(result)
    # Only this private artificial child uses typed local multiprocessing transport.
    ch.send((dictionary is result[2], dictionary, session.events[-2:]))
    ch.close()


def reject(name, fn, expected):
    try:
        fn()
    except files.Stop as exc:
        check(name, str(exc), expected)
        return
    raise AssertionError(name)


def make(part, case):
    path = OUT / part / case
    path.mkdir()
    meta = path.stat()
    return adapter.Store(path, meta.st_dev, meta.st_ino)


class Origin:
    def __init__(self, case, pid, peer):
        self.mode = ''
        self.case = case
        self.compared = ()
        self.states = ('NOT_ACQUIRED','NOT_ENTERED')
        self.purpose = 'primary'
        self.rows = None
        self.trace = []
        self.depth = 0
        self.final_reads = 0
        self.reader = relay.Process(os.getpid(), 'toy-reader-' + case)
        self.writer = relay.Process(pid, peer)
        self.admin = make('admin', case)
        locks = make('locks', case)
        path = locks.directory / 'lock'
        files.once(path, b'X')
        info = path.stat()
        self.pin = relay.LockFile('toy-host', locks, path, info.st_dev, info.st_ino)
        obj = OUT / 'objects' / case
        attr = obj.stat()
        self.a = toy.reg.Activation('fixture-' + case, toy.binding(case), obj, attr.st_dev,
                                    attr.st_ino, 10, 20)
        self.issue = relay.Issue(self.a, self.pin, 'allocation-' + case,
                                 relay.Process(pid, 'toy-launch-' + case), self.reader)

    def profile(self, frame, event, arg):
        if event == 'return' and frame.f_code is Mutex.acquire.__code__ and arg is True:
            self.depth += 1
        if event == 'return' and frame.f_code is Mutex.release.__code__:
            self.depth -= 1

    def record(self, role, ref):
        if self.depth != 1 or ref != self.a.reference:
            raise AssertionError(('unlocked or foreign read', role, self.depth, ref))
        self.trace.append(role)

    def stamp(self):
        return adapter.Stamp('fixture-' + self.case, toy.binding(self.case),
                             'allocation-' + self.case, 'held-1', self.writer, self.pin)

    def issuer(self, ref):
        self.record('I', ref)
        r = adapter.Registration(self.issue, self.admin, 'held-1', self.purpose,
                                 True, self.mode == 'revoked')
        if self.mode == 'absent':
            return ()
        if self.mode == 'duplicate':
            return r, r
        return (r,)

    def holder(self, ref):
        self.record('H', ref)
        if self.mode == 'no-hold':
            return ()
        s = self.stamp()
        if self.mode == 'epoch':
            s = replace(s, epoch='held-0')
        if self.mode == 'start':
            s = replace(s, writer=replace(s.writer, incarnation='prior'))
        if self.mode == 'lease':
            return (adapter.Holding(s, 'RELEASED','HELD'),)
        return (adapter.Holding(s, *self.states),)

    def receiver(self, ref):
        self.record('R', ref)
        if self.mode == 'no-receive':
            return ()
        s = self.stamp()
        if self.mode == 'channel':
            s = replace(s, writer=replace(s.writer, incarnation='prior'))
        rows = self.rows
        if rows is not None:
            self.final_reads += 1
            if self.mode == 'no-parent':
                rows = None
            if self.mode == 'changed' and self.final_reads == 3:
                rows = dict(rows, primary=replace(rows['primary'], reference='different'))
        return (adapter.Reception(s, self.reader, self.compared, rows),)

    def load(self):
        return adapter.load(reference=self.a.reference, principal='synthetic-reader',
                            pin=self.pin, issuer=self.issuer, holder=self.holder,
                            receiver=self.receiver, parent=toy.parent, clock=lambda: 15)

    def status(self):
        return toy.claim29i.status(store=self.admin, principal='synthetic-reader',
                                   activation=self.a)


def run(case, reason):
    print('CASE', case, flush=True)
    make('objects', case)
    ctx = get_context('spawn')
    pipe, child = ctx.Pipe()
    proc = ctx.Process(target=writer, args=(case, child))
    proc.start()
    child.close()
    tag, pid, peer = recv(pipe)
    check('child', (tag, pid, pid != os.getpid()), ('peer', proc.pid, True))
    c = Origin(case, pid, peer)
    sys.setprofile(c.profile)
    try:
        if case == 'valid':
            for c.mode, why in [('absent','missing or ambiguous Registration'),
                                ('duplicate','missing or ambiguous Registration'),
                                ('no-hold','missing or ambiguous Holding'),
                                ('no-receive','missing or ambiguous Reception'),
                                ('epoch','holding scope'), ('start','writer incarnation'),
                                ('channel','writer incarnation'),
                                ('revoked','inactive registration')]:
                reject(c.mode, c.load, why)
                check('no take ' + c.mode, (c.status(), c.depth), ('UNCLAIMED', 0))
            c.mode = ''
            c.trace.clear()
        port, finish = c.load()
        check('take', (c.status(), c.depth), ('UNCONFIRMED',0))
        send(pipe, 'start')
        c.states = ('HELD','HELD')
        for kind in toy.KINDS:
            check('commit', recv(pipe), ['committed',kind])
            c.purpose = kind
            send(pipe, 'continue')
            name, auth, purpose = recv(pipe)
            check('lookup', (name,purpose), ('lookup',kind))
            seen, used, ref, digest, raw = port.lookup(toy.decode(auth), purpose)
            send(pipe, 'opened', asdict(seen), used, ref, digest, raw.hex())
            check('parent compared', recv(pipe), ['compared',kind])
            c.compared += (kind,)
            send(pipe, 'continue')
        if not pipe.poll(30):
            raise RuntimeError('missing original')
        direct, rows, releases = pipe.recv()
        pipe.close()
        proc.join(30)
        check('original third item and two releases', (direct, releases, proc.exitcode),
              (True, ['physical.release','source.release'], 0))
        check('original typed receipts', list(rows.items()),
              [(k, toy.oracle(c.a.binding)[k][1]) for k in toy.KINDS])
        check('all reads under one lock before finish', ''.join(c.trace), 'I' + 'IHR'*18)
        c.states, c.rows, c.mode = ('RELEASED','RELEASED'), rows, case
        if reason:
            reject(case, finish, reason)
        else:
            check('complete', finish(), True)
        check('release evidence reads', c.final_reads, 1 if case in ('lease','no-parent') else 3)
        check('final source reads', ''.join(c.trace), 'I' + 'IHR'*(18+c.final_reads))
        check('final status and unlocked', (c.status(), c.depth),
              ('UNCONFIRMED' if reason else 'CONFIRMED',0))
    finally:
        sys.setprofile(None)


if __name__ == '__main__':
    from dataclasses import asdict
    print('synthetic reader', os.getpid(), sys.platform, sys.version, flush=True)
    for part in ('objects','admin','locks'):
        (OUT / part).mkdir()
    reject('absent original output', lambda: adapter.project_parent(None), 'missing parent output')
    run('valid', None)
    run('lease', 'unresolved lease')
    run('no-parent', 'incomplete parent output')
    run('changed', 'parent return changed')
    print('RESULT: PASS', flush=True)
