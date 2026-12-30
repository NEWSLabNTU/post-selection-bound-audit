"""29L synthetic integration only. No real provider, credential or workload.
Child: cursor, original producer, artificial host and original parent / writer.
Parent process: independently provisioned reader and precomputed toy oracle.
Only JSON bytes cross the pipe. No call to a scoring or deployment entry.
"""
from dataclasses import asdict
from hashlib import sha256
import json
from multiprocessing import get_context
import os
from pathlib import Path
import sys
from types import SimpleNamespace as NS

HERE = Path(__file__).resolve().parent
OUT = HERE / 'records' / 'layers'
T5 = HERE.parents[4]
WF = T5 / 'cl1331_wf_nuplan_142'
W = WF / 'primary_29a' / 'host_29h' / 'edge_29h' / '29i'
sys.path[:0] = list(map(str, [HERE.parent / part for part in
                      ('29j', 'critical', 'claim', 'next_r2')] + [
                      HERE.parents[1], WF / 'primary_29a', WF / 'pc_parent_1228',
                      WF / 'evidence_link_pc_1228', T5 / 'cl_mainline_coord_resume_20261226/takeover/reg29i',
                      W / '29k', W / '29j', W / 'runtime']))
import file29
import parent
import service_link as service
import registry29i as reg
import claim29i
import critical29i
from mutex29j import Mutex
import cursor29k
import live29j
import producer29i

KINDS = ('primary', 'prior', 'forced', 'bilateral')
SEEDS = (20261006, 20261007, 20261008)
KEY, WID = '["toy",1,"center"]', 'fixture01'
DAY = b'artificial-day'
ROSTER = ((KEY, WID),)


def sha(data):
    return sha256(data).hexdigest()


def pack(value):
    return json.dumps(value, separators=(',', ':'), sort_keys=True).encode('ascii')


def binding(case):
    # Fixed artificial approval constants, constructed separately in each process.
    return service.Binding('Wayformer/nuPlan/7b', 'toy-' + case, 17, sha(b'package'),
                           sha(pack(ROSTER)), sha(DAY),
                           tuple((s, str(i)*64) for i, s in enumerate(SEEDS, 1)),
                           (('test', 'local'),), tuple((x, 'fixture') for x in service.EXTERNAL),
                           'synthetic-writer', 'synthetic-reader')


def decode(data):
    for key in ('systems', 'software', 'external'):
        data[key] = tuple(map(tuple, data[key]))
    return service.Binding(**data)


def send(ch, *args):
    ch.send_bytes(pack(args))


def recv(ch):
    if not ch.poll(35):
        raise RuntimeError('missing response')
    return json.loads(ch.recv_bytes())


def check(label, actual, expected):
    print(label, 'observed', actual, 'expected', expected, flush=True)
    if actual != expected:
        raise AssertionError(label)


def monitor(folder):
    opened, higher = [], []

    def audit(event, args):
        if event == 'open' and isinstance(args[0], str):
            p = Path(args[0])
            if p.parent == folder:
                flags = args[2]
                mode = 'x' if flags & os.O_EXCL and flags & os.O_WRONLY else (
                    'r' if not flags & (os.O_WRONLY | os.O_RDWR | os.O_CREAT) else 'other')
                if args[1] is None:
                    opened.append([p.name, mode])
                    if higher != opened:
                        raise AssertionError('unpaired lower event')
                else:
                    if opened != higher or args[1] != mode:
                        raise AssertionError('unpaired higher event')
                    higher.append([p.name, mode])
    sys.addaudithook(audit)
    def paired():
        if opened != higher:
            raise AssertionError('incomplete open pair')
        return opened
    return paired


class RemoteReader:
    identity = 'synthetic-reader'

    def __init__(self, ch):
        self.ch = ch

    def lookup(self, auth, kind):
        send(self.ch, 'lookup', asdict(auth), kind)
        row = recv(self.ch)
        if row[0] == 'refused':
            raise file29.Stop(row[1])
        tag, observed, purpose, ref, digest, raw = row
        if tag != 'opened':
            raise ValueError(tag)
        return decode(observed), purpose, ref, digest, bytes.fromhex(raw)


class SyntheticSession:
    """One dummy capture. Only the actual handoff and receipt paths are exercised."""
    def __init__(self, case, ch):
        self.ch = ch
        self.auth = binding(case)
        self.writer = file29.Writer(OUT / 'objects' / case, self.auth.writer_id)
        self.events = []
        self.active = True
        self.order = NS(binding=self.auth, shape=NS(windows=1))
        b = self.auth
        self.scope = parent.Scope(b.batch, b.generation, b.package, b.keys, b.day, ROSTER)
        self.packs = {}
        self.sources = []
        self.predictions = {}
        self.capture = NS(rows=[], metrics=[], spent=False, errors=[])
        for seed, digest in b.systems:
            row = dict(key=dict(recording_id='toy', anchor_us=1, center_id='center'),
                       window_id=WID, actions=['artificial'])
            windows = [row]
            ledger = NS(sha256=digest, windows=windows)
            self.packs[seed] = dict(metadata=dict(rows=[dict(key=KEY)]),
                                    windows=windows, private=dict(window_id=(WID,)))
            result = (self.array((1,6,60,5), seed), self.array((1,6), 1), self.array((1,), 0))
            self.predictions[seed] = result
            self.sources.append((seed, ledger, row, result))

    @staticmethod
    def array(shape, token):
        return NS(shape=shape, flags=NS(writeable=False), token=token)

    def reserve(self, order):
        self.events.append('reserve')
        def release():
            self.active = False
            self.events.append('source.release')
            return True
        return NS(binding=self.auth, start=0, valid=lambda o: self.active and o is self.order,
                  release=release)

    def head(self, lease, order):
        self.events.append('head')
        def read():
            self.events.append('take')
            return dict(key=KEY, window_id=WID, slot=0, target_xy=self.array((30,2), 9),
                        predictions_by_seed=self.predictions, mask30=self.array((30,), 30),
                        mask_accepted=True, reason=None, sources=tuple(self.sources))
        return 17, 0, KEY, WID, read

    def push(self, key, predictions, target_xy, accepted, *, mask30, reason):
        self.events.append('push')
        if not accepted or reason is not None or any(
                predictions[s] is not self.predictions[s] for s in SEEDS):
            raise ValueError('delivery')
        self.capture.rows.append(dict(key=key, predictions_by_seed=predictions,
                                      target_xy=target_xy, mask30=mask30))
        self.capture.metrics.extend((s,0,key,self.array((1,),0)) for s in SEEDS)

    def parent_path(self, reader):
        owner = self
        class Batch:
            fatal = None

            def __init__(self, *args):
                pass

            def run(self, proxy, host, **kw):
                row, = proxy.rows
                item = [row['key'], [v[0].token for v in row['predictions_by_seed'].values()],
                        row['target_xy'].token, row['mask30'].token]
                receipt = kw['commit'](item)
                proxy.complete(host, operations=())
                return (((receipt,1),2),3), dict(label='toy', forced=4, bilateral=5)

        def close(host, *, operations):
            tuple(operations)
            owner.capture.rows.clear()
            owner.capture.metrics.clear()
            owner.capture.spent = True

        def order_test(roster, rows):
            if roster != rows:
                raise ValueError('roster')

        def stage(scope, host, cap, name):
            if name.startswith('read.'):
                kind = name.split('.')[1]
                if self.writer.pending != kind:
                    raise ValueError('pending')
                self.events.append('committed.' + kind)
                send(self.ch, 'committed', kind)
                if recv(self.ch) != ['continue']:
                    raise ValueError('protocol')
            if name.startswith('confirmed.'):
                kind = name.split('.')[1]
                self.writer.confirmed(kind)
                self.events.append(name)
                send(self.ch, 'compared', kind)
                if recv(self.ch) != ['continue']:
                    raise ValueError('protocol')
            return True

        self.capture.complete = close
        host = NS(main=NS(packages=self.packs, keys=(KEY,)))
        wire = NS(SEEDS=SEEDS, Batch=Batch, check_order=order_test,
                  header=lambda r,w: (r['key'],w['window_id']))
        lib = NS(wire=wire, bands=NS(v2=None), flow=NS(keys=lambda _: sha(pack(ROSTER))),
                 **dict.fromkeys(('joint','post','daily3','link','sections','six','core','join','choice')))
        out = service.Outputs(parent, self.scope, self.auth, self.writer, reader, self.events.append)
        lease = NS(live=stage, release=lambda: self.events.append('physical.release'))
        serv = NS(acquire=lambda *args: lease, writer=out, reader=out,
                  encode=lambda kind, value: pack([kind,value]), ret=NS(), means=NS(MENUS=()),
                  predictions=NS(check=None), open_new=None, open_means=None, scale=None)
        return parent.run(lib, host, self.capture, self.scope, DAY, serv)

    def run_once(self, *, current, producer, reader, **kw):
        for step in ('before_attempt', 'enter', 'install'):
            if not current(self.order, step, None) or producer.position(self.order) != 0:
                raise ValueError('position')
            if step == 'before_attempt':
                self.writer.begin(self.auth)
                self.events.append('attempt')
        producer.emit(self.push)
        return self.parent_path(reader)

    def status(self):
        return dict(state='RETURNED', stream='DRAINED', lease='RELEASED')


def write_case(case, ch):
    opened = monitor(OUT / 'objects' / case)
    s = SyntheticSession(case, ch)
    acquire = cursor29k.bind(s.order, s.scope, reserve=s.reserve, head=s.head,
                             from_live=live29j.from_live)
    run = producer29i.Run(s)
    try:
        _, _, receipts = run.run_once(
            order=s.order, scope=s.scope, observed=s.auth, packs=s.packs, day=DAY,
            services=None, acquire=acquire, current=lambda *_: True, reader=RemoteReader(ch),
            host_budget=None, read_budget=None)
        result = [asdict(r) for r in receipts.values()]
        outcome = 'returned'
    except file29.Stop as exc:
        outcome, result = str(exc), []
    send(ch, 'done', os.getpid(), outcome, result, s.events, opened(), s.writer.pending,
         s.writer.index, run.state, run.ownership)
    ch.close()


def oracle(a):
    # Independent hand calculation, before any writer is launched.
    data = (['["toy",1,"center"]', [20261006,20261007,20261008], 9, 30], [1,2,3],
            {'label':'toy','forced':4}, {'label':'toy','bilateral':5})
    result = {}
    for kind, item in zip(KINDS, data):
        body = pack([kind, item])
        digest = sha(body)
        reference = sha(pack([sha(pack(asdict(a))), kind, digest, len(body)]))
        receipt = parent.Receipt(a.batch, 17, a.package, a.keys, kind, reference, digest)
        result[kind] = (body, receipt)
    return result


def one(case, revoke):
    print('CASE', case, flush=True)
    obj, adm = OUT / 'objects' / case, OUT / 'admin' / case
    obj.mkdir()
    adm.mkdir()
    opened = monitor(obj)
    a = binding(case)
    expected = oracle(a)
    s, t = obj.stat(), adm.stat()
    activation = reg.Activation('demo-' + case, a, obj, s.st_dev, s.st_ino, 10, 20)
    store = claim29i.Store(adm, t.st_dev, t.st_ino)
    lockfile = adm / 'synthetic.lock'
    file29.once(lockfile, b'L')
    pin = lockfile.stat()
    lock = Mutex(store, lockfile, pin.st_dev, pin.st_ino)
    withdrawn = adm / 'synthetic.withdrawn'
    compared, witness, returned, order = [], [], [], []

    def status():
        return claim29i.status(store=store, principal=a.reader_id, activation=activation)

    def source():
        return reg.Snapshot(activation, KINDS[min(len(compared),3)], True, withdrawn.exists())

    def projection():
        witness.append(True)
        return activation.reference, returned[0]

    c = critical29i.Custody(a.reader_id, activation, store, lock, source, projection)
    check('initial', status(), 'UNCLAIMED')
    port, finish = critical29i.load(custody=c, receipt_type=parent.Receipt, clock=lambda: 15)
    check('claimed', (port.identity, status()), ('synthetic-reader','UNCONFIRMED'))
    context = get_context('spawn')
    pipe, child = context.Pipe()
    proc = context.Process(target=write_case, args=(case, child))
    proc.start()
    child.close()
    kinds = ('primary',) if revoke else KINDS
    for kind in kinds:
        check('commit checkpoint', recv(pipe), ['committed', kind])
        check('on disk before lookup', [(obj / (kind + suffix)).is_file()
                                         for suffix in ('.body','.commit')], [True,True])
        order.append('commit.' + kind)
        if revoke:
            with critical29i.exclusive(c):
                file29.once(withdrawn, b'yes')
            order.append('withdrawn')
        send(pipe, 'continue')
        tag, auth, purpose = recv(pipe)
        check('query fields', (tag, purpose, decode(auth) == a), ('lookup', kind, True))
        try:
            seen, used, ref, digest, raw = port.lookup(decode(auth), purpose)
        except file29.Stop as exc:
            if not revoke:
                raise
            check('withdrawal', str(exc), 'no live permission')
            order.append('refused')
            send(pipe, 'refused', str(exc))
            break
        if revoke:
            raise AssertionError('revoked lookup accepted')
        body, receipt = expected[kind]
        check('independent tuple ' + kind, (seen is a, used, ref, digest, raw == body),
              (True, kind, receipt.reference, receipt.digest, True))
        order.append('opened.' + kind)
        send(pipe, 'opened', asdict(seen), used, ref, digest, raw.hex())
        check('parent comparison', recv(pipe), ['compared', kind])
        compared.append(kind)
        order.append('compared.' + kind)
        send(pipe, 'continue')

    tag, pid, outcome, values, events, writes, pending, index, state, lease = recv(pipe)
    pipe.close()
    proc.join(30)
    check('writer process', (tag, pid, proc.exitcode, pid != os.getpid()),
          ('done', proc.pid, 0, True))
    check('run and original source return', (outcome, pending, index, state, lease),
          ('no live permission','primary',0,'HOLD','RELEASED') if revoke else
          ('returned',None,4,'RETURNED','RELEASED'))
    sequence = ['reserve','attempt','head','take','push']
    for kind in kinds:
        sequence.extend(['write.'+kind, 'committed.'+kind, 'lookup.'+kind])
        if not revoke:
            sequence.append('confirmed.'+kind)
    check('writer sequence', events, sequence+['physical.release','source.release'])
    check('writer exclusive opens', writes, [['attempt','x']] +
          [[k+suffix,'x'] for k in kinds for suffix in ('.body','.commit')])
    check('custodian independent opens', opened(), [] if revoke else
          [[name,'r'] for k in KINDS for name in ('attempt', k+'.commit', k+'.body')])
    check('before private finish', (status(), witness), ('UNCONFIRMED', []))
    check('returned receipts', values == ([] if revoke else [asdict(expected[k][1]) for k in KINDS]), True)
    if revoke:
        check('withdrawn sequence', order, ['commit.primary','withdrawn','refused'])
        check('no parent result', (compared, returned), ([], []))
    else:
        check('independent sequence', order,
              [step+'.'+k for k in KINDS for step in ('commit','opened','compared')])
        returned.append({row['purpose']: parent.Receipt(**row) for row in values})
        check('private reconciliation', finish(), True)
    check('final history', (status(), len(witness)),
          ('UNCONFIRMED',0) if revoke else ('CONFIRMED',1))
    check('persistent markers', sorted(p.suffix for p in adm.iterdir()
                                       if p.suffix in ('.taken','.ok')),
          ['.taken'] if revoke else ['.ok','.taken'])


if __name__ == '__main__':
    print('reader process', os.getpid(), sys.platform, sys.version, flush=True)
    (OUT / 'objects').mkdir()
    (OUT / 'admin').mkdir()
    one('positive', False)
    one('withdrawal', True)
    print('RESULT: PASS', flush=True)
