"""Incremental PC test with an artificial custodian and hand-built files."""
from dataclasses import asdict, replace
from hashlib import sha256
import json
from pathlib import Path
import sys

HERE = Path(__file__).resolve().parent
T5 = HERE.parents[4]
WF = T5 / 'cl1331_wf_nuplan_142'
RECORDS = HERE / 'records'
sys.path[:0] = [str(HERE), str(HERE.parents[1]), str(WF / 'primary_29a'),
                str(WF / 'evidence_link_pc_1228'), str(WF / 'pc_parent_1228'),
                str(T5 / 'cl_mainline_coord_resume_20261226/takeover/reg29i')]

import file29
import parent
import registry29i as reg
import service_link as service
import supply29i

ORDER = ('primary', 'prior', 'forced', 'bilateral')


def digest(data):
    return sha256(data).hexdigest()


def encode(value):
    return json.dumps(value, sort_keys=True, separators=(',', ':')).encode('ascii')


def check(label, actual, expected):
    print(label, 'observed', actual, 'expected', expected, flush=True)
    if actual != expected:
        raise AssertionError(label)


def reject(label, operation, reason):
    try:
        operation()
    except file29.Stop as exc:
        check(label, str(exc), reason)
    else:
        raise AssertionError('unexpected acceptance: ' + label)


def create(path, data):
    with path.open('xb') as handle:
        handle.write(data)


class Artificial:
    def __init__(self, case):
        self.binding = service.Binding(
            'Wayformer/nuPlan/7b', 'toy-' + case, 5, 'pkg', 'ordered', 'day',
            ((20261006, 'a'), (20261007, 'b'), (20261008, 'c')),
            (('toy', 'A'),), tuple((name, 'local') for name in service.EXTERNAL),
            'toy-writer', 'toy-custodian')
        folder = RECORDS / case
        folder.mkdir()
        info = folder.stat()
        self.anchor = reg.Activation('toy-ref-' + case, self.binding, folder,
                                     info.st_dev, info.st_ino, 100, 200)
        self.stage = 'primary'
        self.calls = 0
        self.witness_calls = 0
        self.taken = False
        self.change = None
        self.expected = {}
        self.receipts = {}
        # Ground truth is prepared from literal toy inputs before any lookup.
        token = digest(encode(asdict(self.binding)))
        create(folder / 'attempt', token.encode('ascii'))
        for kind in ORDER:
            payload = b'\x00' + kind.encode('ascii') + b'\xff'
            marker = encode([token, kind, digest(payload), len(payload)])
            self.expected[kind] = (self.binding, kind, digest(marker), digest(payload), payload)
            self.receipts[kind] = parent.Receipt(
                self.binding.batch, 5, 'pkg', 'ordered', kind, digest(marker), digest(payload))
            create(folder / (kind + '.body'), payload)
            create(folder / (kind + '.commit'), marker)
        self.response = (self.anchor.reference, self.receipts)

    def take(self):
        if self.taken:
            raise file29.Stop('custodian spent')
        self.taken = True
        return self.anchor

    def source(self):
        self.calls += 1
        now = reg.Snapshot(self.anchor, self.stage, True, False)
        if self.change and self.calls == 4:
            return self.change(now)
        return now

    def witness(self):
        self.witness_calls += 1
        return self.response

    def load(self, take=None):
        return supply29i.load(principal='toy-custodian', take_once=take or self.take,
                              source=self.source, confirmed=self.witness,
                              receipt_type=parent.Receipt, clock=lambda: 150)

    def read_all(self):
        port, finish = self.load()
        for kind in ORDER:
            self.stage = kind
            result = port.lookup(replace(self.binding), kind)
            if result != self.expected[kind] or result[0] is not self.binding:
                raise AssertionError('independent tuple ' + kind)
        return finish


def run():
    toy = Artificial('complete')
    finish = toy.read_all()
    check('ordered tuples and four fresh reads per purpose', toy.calls, 16)
    check('pending before parent return', toy.witness_calls, 0)
    check('matching independent parent projection', finish(), True)
    reject('repeat finalization', finish, 'reader closed')
    check('witness consumed once', toy.witness_calls, 1)
    reject('same reference at custodian', toy.load, 'custodian spent')
    reject('duplicate delivered by faulty source', lambda: toy.load(lambda: replace(toy.anchor)),
           'activation already used')

    for case, first in [('skipped', 'forced'), ('repeat', 'primary')]:
        toy = Artificial(case)
        port, finish = toy.load()
        if case == 'repeat':
            port.lookup(toy.binding, 'primary')
        toy.stage = first
        before = toy.calls
        reject(case, lambda: port.lookup(toy.binding, first), 'purpose order')
        check(case + ' no poll', toy.calls, before)
        reject(case + ' no confirmation', finish, 'reader closed')

    for case, change, reason in [
        ('withdraw', lambda s: replace(s, revoked=True), 'no live permission'),
        ('shift', lambda s: replace(s, activation=replace(s.activation, reference='other')),
         'activation changed')]:
        toy = Artificial(case)
        toy.change = change
        port, finish = toy.load()
        reject(case, lambda: port.lookup(toy.binding, 'primary'), reason)
        check(case + ' final poll', toy.calls, 4)
        reject(case + ' no retry', lambda: port.lookup(toy.binding, 'primary'), 'reader closed')
        reject(case + ' no adoption', finish, 'reader closed')
        check(case + ' witness unused', toy.witness_calls, 0)

    toy = Artificial('partial')
    port, finish = toy.load()
    port.lookup(toy.binding, 'primary')
    reject('partial', finish, 'incomplete readback')
    check('partial witness unused', toy.witness_calls, 0)
    for case, reason in [('missing', 'missing confirmation'), ('wrong-ref', 'confirmation activation'),
                         ('changed-digest', 'confirmation mismatch'), ('short', 'confirmation order')]:
        toy = Artificial(case)
        finish = toy.read_all()
        if case == 'missing':
            toy.response = None
        if case == 'wrong-ref':
            toy.response = ('foreign', toy.receipts)
        if case == 'changed-digest':
            toy.receipts['primary'] = replace(toy.receipts['primary'], digest='0' * 64)
        if case == 'short':
            toy.receipts.pop('bilateral')
        reject(case, finish, reason)
        reject(case + ' terminal', finish, 'reader closed')
        check(case + ' witness once', toy.witness_calls, 1)
    print('RESULT: PASS')


if __name__ == '__main__':
    with (RECORDS / 'first.txt').open('x', encoding='utf8') as stream:
        sys.stdout = stream
        run()
