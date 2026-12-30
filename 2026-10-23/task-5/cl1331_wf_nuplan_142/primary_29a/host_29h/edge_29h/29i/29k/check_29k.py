"""Synthetic only: two arbitrary rows, in-memory lease and iterator. No service."""
import contextlib
import json
import traceback
from hashlib import sha256
from pathlib import Path
from threading import Thread
from types import SimpleNamespace as Obj

D = Path(__file__).resolve().parent
R = D/'records'
CASES = [["wrong_lease","source ownership","reserve"],["late","late start","reserve"],["generation","header generation","head"],["expired","expired","head"],["slot","header position","head"],["key","header identity","head"],["reenter","concurrent or recursive access","read"],["changed","changed window","read"],["revoked","expired","read"],["push_failed","planned push failure","push"],["release_unknown","release unknown","done"],["after_return","closed","done"],["compete","concurrent or recursive access","read"]]


def check(name, actual, expected):
    print(name,'observed',actual,'expected',expected,flush=True)
    if actual != expected:
        raise AssertionError(name)


def module(path, pin):
    raw = path.read_bytes()
    check(path.name,sha256(raw).hexdigest(),pin)
    space = {'__name__':'manual_'+path.stem}
    exec(compile(raw,str(path),'exec'),space)
    return Obj(**space)


class Planned(RuntimeError):
    pass


class Manual:
    """Not a site. Real producer29i.Run, _Feed and live29j, no writer, host or receipts."""
    def __init__(self, mode):
        self.mode, self.events, self.active = mode, [], True
        self.start = 1 if mode=='late' else 0
        self.systems = tuple((s,str(n)*64) for n,s in enumerate((20261006,20261007,20261008),1))
        issued = Obj(generation=7, systems=self.systems)
        self.binding = Obj(generation=8, systems=self.systems) if mode=='wrong_lease' else issued
        self.order = Obj(binding=issued,shape=Obj(windows=2))
        self.roster = tuple((json.dumps(['made-up',i,'fixture']),str(i)*64) for i in (1,2))
        self.scope = Obj(roster=self.roster,generation=7)
        self.indices = iter((0,1))
        self.packs, self.ledgers = {}, {}
        for s, index in self.systems:
            rows = [dict(key={'recording_id':'made-up','anchor_us':i+1,'center_id':'fixture'},
                         window_id=wid,actions=[object()]) for i,(k,wid) in enumerate(self.roster)]
            self.ledgers[s] = Obj(windows=rows,sha256=index)
            self.packs[s] = dict(windows=rows,private={'window_id':tuple(w for k,w in self.roster)},
                                 metadata={'rows':[dict(key=k) for k,w in self.roster]})
        self.claim = cursor.bind(self.order,self.scope,reserve=self.reserve,head=self.head,
                                 from_live=live.from_live)
        self.raw = None

    def reserve(self, order):
        self.events.append('reserve')
        if order is not self.order:
            raise AssertionError('wrong reservation')
        return self

    def acquire(self, order):
        held = self.claim(order)
        # Retain the same bound method solely to challenge re-entry and stale use.
        self.take, self.held = held._take, held
        return held

    def valid(self, order):
        return order is self.order and self.active

    def head(self, lease, order):
        if lease is not self or order is not self.order:
            raise AssertionError('lease identity')
        i = next(self.indices)
        self.events.append('head'+str(i))
        key, wid = self.roster[i]
        if self.mode=='expired':
            self.active = False
        return (8 if self.mode=='generation' else 7, 1 if self.mode=='slot' else i,
                self.roster[1][0] if self.mode=='key' else key, wid, lambda: self.read(i))

    def read(self, i):
        self.events.append('read'+str(i))
        if self.mode=='reenter':
            self.take()
        if self.mode=='compete' and i==0:
            seen = []
            def other():
                try:
                    self.take()
                except cursor.Stop as exc:
                    seen.append(str(exc))
            peer = Thread(target=other)
            peer.start()
            peer.join()
            check('other thread',seen,[dict((n,e) for n,e,_ in CASES)['compete']])
            self.events.append('peer_denied')
        key,wid = self.roster[i]
        preds = {s:(Obj(shape=(1,6,60,5)),Obj(shape=(1,6)),Obj(shape=(1,)))
                 for s,h in self.systems}
        if i:
            preds[self.systems[1][0]] = None
        refs = tuple((s,l,l.windows[i],preds[s]) for s,l in self.ledgers.items())
        self.raw = dict(key=key,window_id=wid,sources=refs,predictions_by_seed=preds,
                        target_xy=object(),mask_accepted=not i,mask30=object(),
                        reason='mask' if i else None,slot=1 if self.mode=='changed' else i)
        if self.mode=='revoked':
            self.active = False
        return self.raw

    def release(self):
        self.events.append('source_return')
        self.active = False
        return self.mode!='release_unknown'

    def push(self, key, predictions, xy, accepted, *, mask30, reason):
        d = self.raw
        self.events.append('push'+str(d['slot']))
        check('same refs',key is d['key'] and xy is d['target_xy'] and mask30 is d['mask30']
              and accepted is d['mask_accepted'] and reason is d['reason']
              and tuple(predictions)==tuple(d['predictions_by_seed'])
              and all(predictions[s] is v for s,v in d['predictions_by_seed'].items()),True)
        if self.mode=='push_failed':
            raise Planned('planned push failure')

    def control(self, order, stage, bill):
        if order is not self.order:
            raise AssertionError('order identity')
        self.events.append(stage)
        return True

    def run_once(self, *, current, producer, **unused):
        # Inert stand-in for the session side of the existing 29I signature only.
        for stage in ('before_attempt','enter'):
            check(stage,current(self.order,stage,None),True)
            check('fresh '+stage,producer.position(self.order),0)
        try:
            check('install',current(self.order,'install',None),True)
            check('fresh install',producer.position(self.order),0)
            self.events.append('ready')
            producer.emit(self.push)
            check('drained position',self.held.position(self.order),2)
        finally:
            self.events.append('host_return')

    def status(self):
        return dict(state='RETURNED',stream='DRAINED',lease='RELEASED')


def run_case(mode, expected, until):
    fixture = Manual(mode)
    run = producer.Run(fixture)
    out = 'ok'
    try:
        run.run_once(order=fixture.order,observed=None,scope=fixture.scope,packs=fixture.packs,
                     day=None,services=None,acquire=fixture.acquire,current=fixture.control,
                     reader=None,host_budget=None,read_budget=None)
    except (Planned,cursor.Stop,producer.Stop) as exc:
        out = str(exc)
    success = mode in ('normal','after_return','compete')
    check('CASE '+mode,out,'ok' if success else expected)
    check('state '+mode,(run.state,run.ownership),
          ('RETURNED' if success else 'HOLD',
           'RELEASE_UNKNOWN' if mode=='release_unknown' else 'RELEASED'))
    events = ['before_attempt','reserve']
    if until != 'reserve':
        events += ['enter','install','ready','head0']
        if until in ('read','push','done'):
            events += ['read0']
        if mode=='compete':
            events += ['peer_denied']
        if until in ('push','done') or mode=='compete':
            events += ['push0']
        if until=='done' or mode=='compete':
            events += ['head1','read1','push1']
        events += ['host_return']
    events += ['source_return']
    check('trace '+mode,fixture.events,events)
    for what, op, reason in [('stale',fixture.take,expected if mode=='after_return' else 'closed'),
                             ('claim',lambda:fixture.claim(fixture.order),'acquire spent'),
                             ('release',fixture.held.release,'closed')]:
        actual = 'unexpected return'
        try:
            op()
        except cursor.Stop as exc:
            actual = str(exc)
        check(what+' '+mode,actual,reason)
    check('no more callbacks '+mode,fixture.events==events,True)


def main():
    global cursor, producer, live
    cursor = module(D/'cursor29k.py','d9440c4dcf77c086121fa5bcbff373bc5e1397ac1194e90c962ff4883136ce29')
    producer = module(D.parent/'runtime/producer29i.py','ae6ea17f37f6341559a1850064d3c526bec769790de6d64ed71351eab9c77bd4')
    live = module(D.parent/'29j/live29j.py','3a7a76306ecbb4e457ffbc5cec4da46541dfbf47bf479d7b47279a90186859b8')
    plans=(D/'PLAN_29K.tsv').read_text(encoding='utf-8').splitlines()[1:]
    check('plan',[(x.split('\t')[0],x.split('\t')[3]) for x in plans],
          [(a,b) for a,b,c in CASES])
    run_case('normal','ok','done')
    for args in CASES:
        run_case(*args)
    print('RESULT: PASS')

if __name__=='__main__':
    with (R/'first_29k.txt').open('x',encoding='utf-8',newline='\n') as log:
        with contextlib.redirect_stdout(log),contextlib.redirect_stderr(log):
            try:
                main()
            except BaseException:
                traceback.print_exc()
                raise
