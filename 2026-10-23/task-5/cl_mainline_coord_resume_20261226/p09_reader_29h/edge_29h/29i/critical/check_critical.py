"""Deterministic contention on synthetic holder state. No writer or host."""
from concurrent.futures import ThreadPoolExecutor
from dataclasses import replace
from pathlib import Path
from threading import Event, Lock
import sys

HERE = Path(__file__).resolve().parent
OUT = HERE / 'records'
sys.path[:0] = [str(HERE), str(HERE.parent / 'claim'), str(HERE.parent / 'next_r2')]
import check_supply as toy
import claim29i
import critical29i as api

toy.RECORDS = OUT / 'objects'
check, reject = toy.check, toy.reject


class Probe:
    def __init__(self):
        self.lock = Lock()
        self.blocked = Event()
        self.deny = False

    def acquire(self):
        if self.deny:
            return False
        if self.lock.acquire(False):
            return True
        self.blocked.set()
        return self.lock.acquire(timeout=15)

    def release(self):
        self.lock.release()


class Case:
    def __init__(self, label):
        self.label = label
        self.f = toy.Artificial(label)
        self.mutex = Probe()
        self.revoked = False
        self.hook = None
        self.modify = lambda s: s
        self.c = api.Custody('toy-custodian', self.f.anchor, store, self.mutex,
                             self.source, self.f.witness)

    def source(self):
        snapshot = replace(self.f.source(), revoked=self.revoked)
        if self.hook:
            self.hook()
        return self.modify(snapshot)

    def status(self):
        return claim29i.status(store=store, principal=self.c.principal,
                               activation=self.f.anchor)

    def load(self):
        return api.load(custody=self.c, receipt_type=toy.parent.Receipt, clock=lambda: 150)

    def read(self):
        port, finish = self.load()
        for kind in toy.ORDER:
            self.f.stage = kind
            port.lookup(self.f.binding, kind)
        return finish

    def withdraw(self):
        with api.exclusive(self.c):
            seen = self.status()
            self.revoked = True
            return seen

    def compete(self, pool, final):
        # Stop inside the first take poll or after the last confirmation poll
        # has sampled authority, while the corresponding file is still absent.
        if final and not self.f.witness_calls:
            return
        self.hook = None
        check(self.label + ' before publish', self.status(),
              'UNCONFIRMED' if final else 'UNCLAIMED')
        self.waiter = pool.submit(self.withdraw)
        check(self.label + ' competing withdrawal blocked', self.mutex.blocked.wait(5), True)


def run(pool):
    for final in (False, True):
        stage = 'finish' if final else 'take'
        c = Case(stage + '-first')
        action = c.read() if final else c.load
        c.hook = lambda: c.compete(pool, final)
        result = action()
        check(stage + ' result', result if final else result[0].identity,
              True if final else 'toy-custodian')
        expected = 'CONFIRMED' if final else 'UNCONFIRMED'
        check(stage + ' state seen under withdrawal lock', c.waiter.result(10), expected)
        check(stage + ' withdrawn', c.revoked, True)
        check(stage + ' history', c.status(), expected)
        if not final:
            reject('post-take withdrawal', lambda: result[0].lookup(c.f.binding, 'primary'),
                   'no live permission')

        c = Case('withdraw-before-' + stage)
        action = c.read() if final else c.load
        with api.exclusive(c.c):
            waiter = pool.submit(action)
            check(stage + ' competing operation blocked', c.mutex.blocked.wait(5), True)
            c.revoked = True
        reject('withdraw before ' + stage, lambda: waiter.result(10), 'no live permission')
        check(stage + ' witness unused', c.f.witness_calls, 0)
        check(stage + ' withdrawal first history', c.status(),
              'UNCONFIRMED' if final else 'UNCLAIMED')

    c = Case('absent')
    for field, value, reason in (
            ('holder', None, 'missing custody'),
            ('principal', '', 'identity'),
            ('mutex', None, 'missing mutex'),
            ('activation', None, 'missing registration'),
            ('store', replace(store, inode=store.inode + 1), 'directory identity')):
        obj = None if field == 'holder' else replace(c.c, **{field: value})
        reject('missing or wrong ' + field,
               lambda: api.load(custody=obj, receipt_type=toy.parent.Receipt, clock=lambda: 150),
               reason)
        check(field + ' no claim', c.status(), 'UNCLAIMED')

    for case, reason in [('lock-denied', 'no custody lock'), ('permission', 'no live permission'),
                         ('batch', 'activation changed'), ('directory', 'activation changed')]:
        c = Case(case)
        finish = c.read()
        if case == 'lock-denied':
            c.mutex.deny = True
        elif case == 'permission':
            c.modify = lambda s: replace(s, authorized=False)
        elif case == 'directory':
            c.modify = lambda s: replace(s, activation=replace(s.activation,
                                                               inode=s.activation.inode + 1))
        else:
            c.modify = lambda s: replace(s, activation=replace(s.activation,
                binding=replace(s.activation.binding, batch='different')))
        reject(case, finish, reason)
        check(case + ' witness unused', c.f.witness_calls, 0)
        check(case + ' no confirmation', c.status(), 'UNCONFIRMED')
        reject(case + ' terminal', finish, 'finish spent')
        check(case + ' lock released', c.mutex.lock.locked(), False)
    check('only successful finish registered', len(list(base.glob('*.ok'))), 1)
    print('RESULT: PASS', flush=True)


if __name__ == '__main__':
    toy.RECORDS.mkdir()
    base = OUT / 'admin'
    base.mkdir()
    meta = base.stat()
    store = claim29i.Store(base, meta.st_dev, meta.st_ino)
    with ThreadPoolExecutor(max_workers=1) as pool:
        run(pool)
