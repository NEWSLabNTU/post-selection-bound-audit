"""Independent Windows spawn interpreters and artificial registrations only."""
from dataclasses import replace
from multiprocessing import get_context
import os
from pathlib import Path
import sys

HERE = Path(__file__).resolve().parent
OUT = HERE / 'records'
sys.path[:0] = [str(HERE), *(str(HERE.parent / part) for part in
                            ('critical', 'claim', 'next_r2'))]
import check_supply as toy
import claim29i
import critical29i
from mutex29j import Mutex

toy.RECORDS = OUT / 'objects'
check, reject = toy.check, toy.reject
ctx = get_context('spawn')


def recv(conn):
    if not conn.poll(30):
        raise RuntimeError('handshake timeout')
    return conn.recv()


def worker(role, fixture, pins, link):
    store, path, dev, ino = pins
    mutex = Mutex(*pins)
    withdrawn = store.directory / 'toy.revoked'
    link.send((os.getpid(), sys.platform, dev, ino))

    def history():
        return claim29i.status(store=store, principal='toy-custodian',
                               activation=fixture.anchor)

    def pause():
        link.send(('held', history()))
        if recv(link) != 'continue':
            raise RuntimeError('handshake')

    def probe():
        got = mutex.acquire(blocking=False)
        if got:
            mutex.release()
        link.send(('contender acquired', got))

    def source():
        original = fixture.source()
        result = replace(original, revoked=withdrawn.exists())
        if role == 'crash' and fixture.calls == 2:
            pause()  # .taken is durable, and load still holds the lock
            os._exit(23)
        if role == 'confirm' and fixture.witness_calls:
            pause()  # final permission sampled but no .ok yet
        return result

    c = critical29i.Custody('toy-custodian', fixture.anchor, store, mutex,
                            source, fixture.witness)

    def load():
        return critical29i.load(custody=c, receipt_type=toy.parent.Receipt, clock=lambda: 150)

    if role in ('withdraw', 'late-withdraw'):
        if role == 'late-withdraw':
            probe()
        with critical29i.exclusive(c):
            before = history()
            toy.file29.once(withdrawn, b'withdrawn')
            if role == 'withdraw':
                pause()
        link.send(('withdrawn', before))
        return

    if role == 'replay':
        probe()
    try:
        port, finish = load()
        if role in ('confirm', 'pending'):
            for kind in toy.ORDER:
                fixture.stage = kind
                port.lookup(fixture.binding, kind)
            if role == 'pending':
                link.send(('pending', history()))
                if recv(link) != 'finish':
                    raise RuntimeError('handshake')
                probe()
            result = finish()
        else:
            result = 'unexpected load'
    except toy.file29.Stop as exc:
        result = str(exc)
    link.send((result, history(), fixture.witness_calls))


class Job:
    def __init__(self, role, f, pins):
        self.role = role
        self.pipe, peer = ctx.Pipe()
        self.proc = ctx.Process(target=worker, args=(role, f, pins, peer))
        self.proc.start()
        peer.close()
        self.expect((self.proc.pid, 'win32', *pins[2:]))

    def expect(self, target):
        check(self.role, recv(self.pipe), target)

    def close(self, code=0):
        self.proc.join(30)
        check(self.role + ' exit', self.proc.exitcode, code)
        self.pipe.close()


def make(name):
    directory = OUT / 'admin' / name
    directory.mkdir()
    path = directory / 'toy.lock'
    toy.create(path, b'L')
    meta, item = directory.stat(), path.stat()
    store = claim29i.Store(directory, meta.st_dev, meta.st_ino)
    return toy.Artificial(name), (store, path, item.st_dev, item.st_ino)


def blocked(holder, waiter):
    check('independent PIDs', len({holder.proc.pid, waiter.proc.pid, os.getpid()}), 3)
    waiter.expect(('contender acquired', False))
    holder.pipe.send('continue')


def run():
    print('platform', sys.platform, sys.version, 'start', ctx.get_start_method(), flush=True)
    toy.RECORDS.mkdir()
    (OUT / 'admin').mkdir()
    f, pins = make('crash')
    reject('wrong inode', Mutex(*pins[:3], pins[3]+1).acquire, 'lock identity')
    holder = Job('crash', f, pins)
    holder.expect(('held', 'UNCONFIRMED'))
    waiter = Job('replay', f, pins)
    blocked(holder, waiter)
    holder.close(23)
    waiter.expect(('occupied', 'UNCONFIRMED', 0))
    waiter.close()

    f, pins = make('withdraw')
    pending = Job('pending', f, pins)
    pending.expect(('pending', 'UNCONFIRMED'))
    owner = Job('withdraw', f, pins)
    owner.expect(('held', 'UNCONFIRMED'))
    pending.pipe.send('finish')
    blocked(owner, pending)
    owner.expect(('withdrawn', 'UNCONFIRMED'))
    owner.close()
    pending.expect(('no live permission', 'UNCONFIRMED', 0))
    pending.close()
    new = Job('fresh', f, pins)
    new.expect(('no live permission', 'UNCONFIRMED', 0))
    new.close()

    f, pins = make('confirm')
    holder = Job('confirm', f, pins)
    holder.expect(('held', 'UNCONFIRMED'))
    waiter = Job('late-withdraw', f, pins)
    blocked(holder, waiter)
    holder.expect((True, 'CONFIRMED', 1))
    holder.close()
    waiter.expect(('withdrawn', 'CONFIRMED'))
    waiter.close()
    new = Job('fresh', f, pins)
    new.expect(('no live permission', 'CONFIRMED', 0))
    new.close()
    print('RESULT: PASS', flush=True)


if __name__ == '__main__':
    run()
