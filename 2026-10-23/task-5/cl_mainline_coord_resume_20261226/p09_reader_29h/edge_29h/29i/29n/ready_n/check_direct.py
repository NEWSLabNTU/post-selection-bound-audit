"""PC delta units only. Reuse old data constructors, no transport or three-party run."""
from dataclasses import replace
import os
from pathlib import Path
import sys
from types import SimpleNamespace as NS

HERE = Path(__file__).resolve().parent
OUT = HERE / 'records'
I = HERE.parents[1]
sys.path[:0] = list(map(str, (HERE, I/'29n2', I/'29n', I/'29l')))
import check_bind as fixtures
import direct_n as d
import parent_events_n as events

toy, base = fixtures.toy, d.base
check, files = toy.check, toy.file29


def reject(label, call, expected):
    try:
        call()
    except RuntimeError as exc:
        check(label, str(exc), expected)
        return
    raise AssertionError(label)


def control_unit():
    fixtures.OUT = OUT
    case = 'delta'
    for part in ('objects','admin','locks'):
        (OUT/part).mkdir()
    (OUT/'objects'/case).mkdir()
    old = fixtures.Origin(case, os.getpid()+1, 'toy-launch-delta')
    ref, pin = old.a.reference, old.pin
    principal = old.a.binding.reader_id
    control = OUT/'fiction.bin'
    files.once(control, b'only a test buffer')
    row = base.Registration(old.issue, old.admin, 'held-1', 'primary', True, False)
    state = NS(signer='fixture', rows=(row,), now=10)
    seen = []
    def verify(raw, key):
        seen.append((raw, key))
        return state.signer, state.rows
    issuer = d.inject(coordinator='fixture', control=control, verify=verify, reference=ref,
                      principal=principal, pin=pin, clock=lambda: state.now)
    def read():
        return issuer(ref)
    with base._locked(pin):
        check('original projection', read()[0] is row, True)
        state.signer = 'different'
        reject('wrong custodian', read, 'control custodian')
        state.signer = 'fixture'
        state.rows = (row, row)
        reject('ambiguous', read, 'missing or ambiguous Registration')
        for field, value, reason in [('revoked',True,'inactive registration'),
                                     ('authorized',False,'inactive registration'),
                                     ('purpose','other','purpose'),
                                     ('epoch','next','control changed')]:
            state.rows = (replace(row, **{field:value}),)
            reject(field, read, reason)
        state.rows = (row,)
        state.now = 20
        reject('end excluded', read, 'inactive')
        check('fresh verification', seen, [(b'only a test buffer',ref)]*8)

    # Only the new receive-side peer projection, no holder nor live authorization.
    channel = [principal, old.a.binding.writer_id, old.reader, old.stamp()]
    inbox = d._Inbox(ref, pin, lambda _: (row,), lambda _: tuple(channel), None, toy.parent)
    with base._locked(pin):
        check('peer matched', inbox.reception(ref)[0].stamp == old.stamp(), True)
        channel[1] = 'different'
        reject('untrusted writer', lambda: inbox.reception(ref), 'channel principals')
        channel[1] = old.a.binding.writer_id
        channel[2] = replace(old.reader, incarnation='stale')
        reject('untrusted start', lambda: inbox.reception(ref), 'local launch')
        channel[2] = old.reader
        channel[3] = replace(old.stamp(), epoch='stale')
        reject('untrusted epoch', lambda: inbox.reception(ref), 'holding scope')

    # Exercise only event ordering, using the old holder fixture for the two phases.
    sys.setprofile(old.profile)
    old.states = ('HELD','HELD')
    def event_box():
        instance = d._Inbox(ref, pin, lambda _: (replace(row,purpose=old.purpose),),
                            lambda _: (principal,old.a.binding.writer_id,old.reader,old.stamp()),
                            old.holder, toy.parent)
        return instance.wrap(base.ReaderPort(principal, lambda auth, k: k), lambda: True)
    port, compared, returned, finish = event_box()
    reject('unpaired', lambda: compared('primary'), 'unpaired comparison')
    reject('failure terminal', lambda: port.lookup(None,'primary'), 'closed reception')
    rows = {k:v[1] for k,v in toy.oracle(old.a.binding).items()}
    def paired():
        port, compared, returned, finish = event_box()
        for k in files.KINDS:
            old.purpose = k
            check('lookup', port.lookup(old.a.binding,k), k)
            check('event '+k, compared(k), True)
        return returned, finish
    returned, finish = paired()
    old.states = ('RELEASED','HELD')
    reject('held physical', lambda: returned(rows), 'event leases')
    old.states = ('HELD','HELD')
    returned, finish = paired()
    old.states = ('RELEASED','RELEASED')
    check('released', returned(rows), True)
    check('private close reached', finish(), True)
    sys.setprofile(None)
    check('event mutex released', old.depth, 0)


def lifecycle_unit():
    # Real parent and producer call. Stand-ins only for the session and business ports.
    log, delivery = [], []
    old = toy.SyntheticSession
    toy.OUT = OUT
    class Session(old):
        def run_once(self, *, current, producer, services, **kw):
            for stage in ('before_attempt','enter','install'):
                if current(self.order, stage, None) is not True:
                    raise AssertionError(stage)
            producer.emit(self.push)
            lease = services.enter(self.scope)
            try:
                return self.parent_call(lease)
            finally:
                lease.release()

        def parent_call(self, lease):
            class Batch:
                fatal = None
                def __init__(self,*args):
                    pass
                def run(self, proxy, host, **kw):
                    receipt = kw['commit']('delta')
                    proxy.complete(host, operations=())
                    return (((receipt,1),2),3), dict(label='toy', forced=4, bilateral=5)
            def close(host, *, operations):
                tuple(operations)
                self.capture.rows.clear()
                self.capture.metrics.clear()
                self.capture.spent = True
            self.capture.complete = close
            host = NS(main=NS(packages=self.packs,keys=(toy.KEY,)))
            wire = NS(SEEDS=toy.SEEDS, Batch=Batch, check_order=lambda a,b: check('order',a,b),
                      header=lambda r,w:(r['key'],w['window_id']))
            lib = NS(wire=wire, bands=NS(v2=None), flow=NS(keys=lambda _:self.auth.keys),
                     **dict.fromkeys(('joint','post','daily3','link','sections','six','core','join','choice')))
            bodies = {}
            def put(scope, kind, raw):
                bodies[kind] = raw
                return 'fixture.' + kind
            def read(scope, kind):
                b = self.auth
                raw = bodies[kind]
                return toy.parent.Receipt(b.batch,b.generation,b.package,b.keys,kind,
                                          'fixture.'+kind,toy.sha(raw)), raw
            inner = NS(live=lambda s,h,c,stage:lease.valid(self.auth,stage),
                       release=lambda:log.append('logical'))
            ports = NS(acquire=lambda *args:inner, writer=NS(put_once=put),reader=NS(read=read),
                       encode=lambda k,v:toy.pack([k,v]), ret=NS(), means=NS(MENUS=()),
                       predictions=NS(check=None),open_new=None,open_means=None,scale=None)
            return toy.parent.run(lib,host,self.capture,self.scope,toy.DAY,ports)
    s = Session('delta',None)
    acquire = toy.cursor29k.bind(s.order,s.scope,reserve=s.reserve,head=s.head,
                                 from_live=toy.live29j.from_live)
    def compared(kind):
        log.append(kind)
        return True
    def returned(rows):
        delivery.append(rows)
        log.append(s.events[-1])
        return True
    physical = NS(binding=s.auth,valid=lambda *_:True,release=lambda:log.append('physical'))
    services = NS(enter=lambda _:physical)
    result = events.run(toy.producer29i.Run(s), services=services, compared=compared,
                        returned=returned, order=s.order, observed=s.auth, scope=s.scope,
                        packs=s.packs, day=toy.DAY, acquire=acquire, current=lambda *_:True,
                        reader=None,host_budget=None,read_budget=None)
    check('lifecycle', log, ['primary','prior','forced','bilateral','logical','physical','source.release'])
    check('original third item', len(delivery)==1 and delivery[0] is result[2], True)
    check('ordered typed receipts', tuple((k,type(v) is toy.parent.Receipt) for k,v in delivery[0].items()),
          tuple((k,True) for k in files.KINDS))
    physical.valid = lambda *_:False
    hook = events._Services(services,compared).enter(s.scope)
    check('denied guard',hook.valid(s.auth,'confirmed.primary'),False)
    check('no extra notification',len(log),7)
    physical.valid = lambda *_:True
    silent = events._Services(services,lambda k:False).enter(s.scope)
    reject('declined event',lambda:silent.valid(s.auth,'confirmed.primary'),'comparison delivery')
    reject('absent dictionary',lambda:events.run(NS(run_once=lambda **kw:(None,None,None)),
           services=services,compared=compared,returned=returned),'parent result')
    check('no fabricated delivery',len(delivery),1)


if __name__ == '__main__':
    control_unit()
    lifecycle_unit()
    print('RESULT: PASS')
