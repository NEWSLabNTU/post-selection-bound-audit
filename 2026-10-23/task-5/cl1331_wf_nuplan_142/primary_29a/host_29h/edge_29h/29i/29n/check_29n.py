"""29N one local synthetic writer callback. No real session, issuer or reader."""
import ast
import contextlib
from dataclasses import replace
from hashlib import sha256
import json
from pathlib import Path
import sys
import traceback
from types import ModuleType, SimpleNamespace as NS

D = Path(__file__).resolve().parent
T5 = D.parents[5]
R = D/'records'
LAB = R/'manual_writer'
PINNED = [
  [
    "file29",
    "cl1331_wf_nuplan_142/primary_29a/file29.py",
    "a3512fe5db650d5e349564707357264447c094aefef0753177024a0bfcb66205"
  ],
  [
    "service_link",
    "cl1331_wf_nuplan_142/evidence_link_pc_1228/service_link.py",
    "054f5e2ba3c6be05e7b665c7a19164ac4962dbcaf46da98ab6f2918f6069fc5b"
  ],
  [
    "reader_edge29h",
    "cl_mainline_coord_resume_20261226/p09_reader_29h/edge_29h/reader_edge29h.py",
    "bf631bfed39ee001b532b4ad44a4dc50545807bc01cf1dbc7990d9a95bf408b5"
  ],
  [
    "registry29i",
    "cl_mainline_coord_resume_20261226/takeover/reg29i/registry29i.py",
    "6817457af0714ab7a617b98e3224180884636d5e00b4170f321c5d30a810a722"
  ],
  [
    "supply29i",
    "cl_mainline_coord_resume_20261226/p09_reader_29h/edge_29h/29i/next_r2/supply29i.py",
    "ffd2d810b250f9d543de76752061b1cd07ca6f4ce9d011b41a485330c306306f"
  ],
  [
    "claim29i",
    "cl_mainline_coord_resume_20261226/p09_reader_29h/edge_29h/29i/claim/claim29i.py",
    "332b76f5f3024964ef14f55fcadfec84a260549e8d67f16832e013d169948d3a"
  ],
  [
    "mutex29j",
    "cl_mainline_coord_resume_20261226/p09_reader_29h/edge_29h/29i/29j/mutex29j.py",
    "5fd370a78e160377bb6e6c96a2bde18045e79566208c7657bcae6ddc9c25aa41"
  ],
  [
    "producer29i",
    "cl1331_wf_nuplan_142/primary_29a/host_29h/edge_29h/29i/runtime/producer29i.py",
    "ae6ea17f37f6341559a1850064d3c526bec769790de6d64ed71351eab9c77bd4"
  ],
  [
    "live29j",
    "cl1331_wf_nuplan_142/primary_29a/host_29h/edge_29h/29i/29j/live29j.py",
    "3a7a76306ecbb4e457ffbc5cec4da46541dfbf47bf479d7b47279a90186859b8"
  ],
  [
    "cursor29k",
    "cl1331_wf_nuplan_142/primary_29a/host_29h/edge_29h/29i/29k/cursor29k.py",
    "d9440c4dcf77c086121fa5bcbff373bc5e1397ac1194e90c962ff4883136ce29"
  ],
  [
    "reservation29l",
    "cl1331_wf_nuplan_142/primary_29a/host_29h/edge_29h/29i/29l/reservation29l.py",
    "2eb884796c862338652709a0c494e17f95b9f157fcca3f93d0077edccfddc797"
  ],
  [
    "entry29n",
    "cl1331_wf_nuplan_142/primary_29a/host_29h/edge_29h/29i/29n/entry29n.py",
    "7b698185726c2079735efd14bb32459387bdffda5ba605a0e6b20949c1473ae3"
  ],
  [
    "probe29n",
    "cl1331_wf_nuplan_142/primary_29a/host_29h/edge_29h/29i/29n/probe29n.py",
    "3b5f821bd0047161b69e6b827e5963fd18fad22797c34b602e16b96d01ded13c"
  ],
  [
    "render29n",
    "cl1331_wf_nuplan_142/primary_29a/host_29h/edge_29h/29i/29n/render29n.py",
    "4874e15244bda47c41ac4204fdbbc639a2cb0607e13151840dd427af641c7e9e"
  ]
]


def eq(label, observed, expected):
    print(label,'observed',observed,'expected',expected,flush=True)
    if observed != expected:
        raise AssertionError(label)


def digest(raw):
    return sha256(raw).hexdigest()


def modules():
    for name, path, expected in PINNED:
        raw = (T5/path).read_bytes()
        eq('sha '+name, digest(raw), expected)
        if name in sys.modules:
            raise AssertionError('shadow '+name)
        module = ModuleType(name)
        sys.modules[name] = module
        module.__file__ = str(T5/path)
        exec(compile(raw,module.__file__,'exec',dont_inherit=True),vars(module))
    return NS(**{name:sys.modules[name] for name,_,_ in PINNED})


def anchor(path):
    info = path.lstat()
    return str(path), info.st_dev, info.st_ino


def fresh(path):
    path.mkdir()
    for folder in ('source','objects','admin'):
        (path/folder).mkdir()
    lock = path/'admin/gate'
    with lock.open('xb') as f:
        f.write(b'\0')
    return dict(source=anchor(path/'source'),objects=anchor(path/'objects'),mutex=anchor(lock))


class Fiction:
    """The synthetic session emulates just the three position checks and one stream."""
    Scope = Assignment = Shape = NS
    start = 0

    def __init__(self, m, case):
        self.case, self.events = case, []
        self.m, self.root = m, LAB/case
        self.Binding, self.active = m.service_link.Binding, True
        self.keys = fresh(self.root)
        adm = self.root/'admin'
        store = m.claim29i.Store(adm,*anchor(adm)[1:])
        self.mutex = m.mutex29j.Mutex(store,adm/'gate',*self.keys['mutex'][1:])
        systems = tuple((s,str(i)*64) for i,s in enumerate(m.service_link.SYSTEMS,1))
        self.binding = self.Binding('manual','fiction',7,'v','k','d',systems,(),(),'A','B')
        self.registration = m.entry29n.Registration('case-A',self.binding,'manual',1,3,**self.keys)
        if case=='inode':
            s = self.registration.source
            self.registration = self.registration._replace(source=(s[0],s[1],s[2]+10000000))
        self.key, self.wid = json.dumps(['made-up',11,'actor']),'artificial'
        self.scope = NS(generation=7,roster=((self.key,self.wid),))
        self.order = NS(binding=self.binding,shape=NS(windows=1),directory=self.keys['objects'][0])
        self.ledgers, self.packs = {}, {}
        for seed, pin in systems:
            row = dict(key=dict(recording_id='made-up',anchor_us=11,center_id='actor'),
                       window_id=self.wid,actions=[object()])
            ledger = self.ledgers[seed] = NS(windows=[row],sha256=pin)
            self.packs[seed] = dict(windows=ledger.windows,private={'window_id':(self.wid,)},
                                    metadata={'rows':[dict(key=self.key)]})
        self.port = m.entry29n._Entry(self,m.producer29i,m.live29j,m.reservation29l,m.file29)
        self.ret = object()
        self.views = 0

    def held(self):
        if not hasattr(self.mutex._owner,'fd'):
            raise AssertionError('unlocked owner observation')

    def snapshot(self):
        self.held()
        self.views += 1
        case, reg = self.case, self.registration
        if case=='ref':
            reg = reg._replace(reference='case-B')
        if case=='generation':
            reg = reg._replace(binding=replace(reg.binding,generation=8))
        if case=='producer':
            reg = reg._replace(producer='other')
        after = 'head' in self.events
        return (reg, object() if case=='mutex' else self.mutex,
                object() if case=='owner' else self, 'B' if case=='caller' else 'A',
                case!='denied', after and case=='revoked', after and case=='stopped')

    def current(self, order, stage, bill):
        return order is self.order and self.case!='original'

    def reserve(self, order):
        self.held()
        eq('marker before owner',self.m.file29.stable(self.root/'source/p09.source.reserved')
           == self.m.file29.token(self.binding) and order is self.order,True)
        self.events.append('reserve')
        return self

    def valid(self, order):
        self.held()
        return self.active and order is self.order

    def head(self, lease, order):
        self.held()
        if lease is not self or order is not self.order:
            raise AssertionError('lease')
        self.events.append('head')
        return (7,0,self.key,self.wid,self.read)

    def read(self):
        self.held()
        self.events.append('read')
        values = {s:(NS(shape=(1,6,60,5)),NS(shape=(1,6)),NS(shape=(1,)))
                  for s in self.ledgers}
        refs = tuple((s,l,l.windows[0],values[s]) for s,l in self.ledgers.items())
        self.raw = dict(key=self.key,window_id=self.wid,slot=0,sources=refs,
                        predictions_by_seed=values,target_xy=object(),mask30=object(),
                        mask_accepted=True,reason=None)
        if self.case=='window':
            self.raw['window_id']='different'
        return self.raw

    def push(self, key, preds, xy, accepted, *, mask30, reason):
        d = self.raw
        eq('outside short lock',hasattr(self.mutex._owner,'fd'),False)
        eq('same references',key is d['key'] and xy is d['target_xy'] and mask30 is d['mask30']
           and accepted is True and reason is None and tuple(preds)==tuple(self.ledgers)
           and all(preds[s] is v for s,v in d['predictions_by_seed'].items()),True)
        self.events.append('push')

    def release(self):
        self.held()
        self.events.append('return')
        self.active=False
        return True

    def run_once(self, *, current, producer, **unused):
        for stage in ('before_attempt','enter','install'):
            eq(stage,current(self.order,stage,None),True)
            eq('position '+stage,producer.position(self.order),0)
        producer.emit(self.push)
        return self.ret

    def status(self):
        return dict(state='RETURNED',lease='RELEASED',stream='DRAINED')

    def call(self):
        return self.port.run_once(registration=self.registration,mutex=self.mutex,
                 owner=self,snapshot=self.snapshot,clock=lambda: 3 if self.case=='expiry' else 2,
                 current=self.current,order=self.order,observed=self.binding,scope=self.scope,
                 packs=self.packs,day=None,services=NS(identity='A'),reader=NS(identity='B'),
                 host_budget=None,read_budget=None)


def run_synthetic(m):
    x = Fiction(m,'normal')
    eq('same result',x.call() is x.ret,True)
    eq('full callback',x.events,['reserve','head','read','push','return'])
    eq('live observations',x.views>3,True)
    try:
        x.call()
    except m.entry29n.Hold as exc:
        eq('reuse',str(exc),'entry spent')
    else:
        raise AssertionError('entry reuse')
    cases = {'ref':'registration changed','generation':'registration changed',
             'producer':'registration changed','mutex':'holder','owner':'holder',
             'caller':'registration changed','inode':'location changed',
             'expiry':'inactive','denied':'inactive','original':'original guard',
             'revoked':'inactive','stopped':'inactive','window':'changed window'}
    for case, reason in cases.items():
        x = Fiction(m,case)
        try:
            x.call()
        except (m.entry29n.Hold,m.cursor29k.Stop) as exc:
            eq(case+' reason',str(exc),reason)
        else:
            raise AssertionError('accepted '+case)
        late = case in ('revoked','stopped','window')
        events = ['reserve','head']+(['read'] if case=='window' else [])+['return'] if late else []
        eq(case+' events',x.events,events)
        eq(case+' reservation',(x.root/'source/p09.source.reserved').exists(),late)
        eq(case+' no lock leaked',hasattr(x.mutex._owner,'fd'),False)
        if case=='original':
            eq('no new observation',x.views,0)


def check_renderer(m):
    render = m.render29n
    inv = render.inventory()
    eq('inventory',len(inv),56)
    layout = dict(host='10.4.42.241',roots=dict(source=['/manual/s',1,11],
            objects=['/manual/o',1,12],mutex=['/manual/admin/m',1,13]),
            software={k:'/manual/code/'+k for k in inv})
    raw = json.dumps(layout).encode()
    shell = render.render(raw,digest(raw)).decode('ascii').splitlines()
    eq('first line',shell[0],'nvidia-smi --help >/dev/null 2>&1 || exit 70')
    expr = ast.parse(shell[-2]).body[0].exc.args[0]
    eq('literal anchors',ast.literal_eval(expr.args[0])==layout['roots'],True)
    eq('literal software',ast.literal_eval(expr.args[1])==
       [(layout['software'][k],v) for k,v in inv.items()], True)
    for case in ('digest','overlap','private','host'):
        copy = json.loads(raw)
        if case=='overlap':
            copy['software']['entry29n.py']=copy['software']['writer29i.py']
        if case=='private':
            copy['software']['entry29n.py']='/manual/s/entry29n.py'
        if case=='host':
            copy['host']='manual-other'
        blob = json.dumps(copy).encode()
        try:
            render.render(blob,'0'*64 if case=='digest' else digest(blob))
        except ValueError as exc:
            eq('layout '+case,str(exc),'request not bound')
        else:
            raise AssertionError('accepted '+case)


def check_body(m):
    paths = fresh(LAB/'observe')
    d = LAB/'code'
    d.mkdir()
    software = []
    for i in range(56):
        p = d/str(i)
        raw = ('artificial-'+str(i)).encode()
        with p.open('xb') as f:
            f.write(raw)
        software.append((str(p),digest(raw)))
    seen = []
    def record(event,args):
        if event=='open' and active:
            seen.append(args[0])
    active = False
    sys.addaudithook(record)
    for case in ('normal','hash','occupied'):
        local = list(software)
        if case=='hash':
            local[-1]=(software[-1][0],'0'*64)
        if case=='occupied':
            with (LAB/'observe/source/p09.source.reserved').open('xb') as f:
                f.write(b'fiction')
        seen.clear()
        active = True
        actual = m.probe29n.inspect(paths,local)
        active = False
        expected = {'normal':('OBSERVED_ONLY','complete',56),
                    'hash':('HOLD','software',55),'occupied':('HOLD','source_slot',0)}[case]
        eq('preflight '+case,actual,dict(zip(('state','step','checked'),expected)))
        eq('no business opens '+case,seen==([] if case=='occupied' else
           [k for k,v in software]),True)


def main():
    m = modules()
    LAB.mkdir()
    run_synthetic(m)
    check_renderer(m)
    check_body(m)
    print('PASS synthetic writer + approved-shape request + observation; no score or launch')


if __name__=='__main__':
    with (R/'first_29n.txt').open('x',encoding='utf-8',newline='\n') as log:
        with contextlib.redirect_stdout(log), contextlib.redirect_stderr(log):
            try:
                main()
            except BaseException:
                traceback.print_exc()
                raise
