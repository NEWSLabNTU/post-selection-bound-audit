"""Local-only 29L acceptance: two clean Windows interpreters and made-up bindings."""
from dataclasses import dataclass
import contextlib
import errno
from hashlib import sha256
import json
import msvcrt
import os
from pathlib import Path
import subprocess
import sys
import time
import traceback
from types import ModuleType, SimpleNamespace as NS

D = Path(__file__).resolve().parent
R = D/'records'
LAB = R/'manual_29l'
PINS = (
    ('file29',D.parents[3]/'file29.py','a3512fe5db650d5e349564707357264447c094aefef0753177024a0bfcb66205'),
    ('cursor29k',D.parent/'29k/cursor29k.py','d9440c4dcf77c086121fa5bcbff373bc5e1397ac1194e90c962ff4883136ce29'),
    ('live29j',D.parent/'29j/live29j.py','3a7a76306ecbb4e457ffbc5cec4da46541dfbf47bf479d7b47279a90186859b8'),
    ('reservation29l',D/'reservation29l.py','2eb884796c862338652709a0c494e17f95b9f157fcca3f93d0077edccfddc797'),
)


def equal(label, actual, expected):
    print(label,'observed',actual,'expected',expected,flush=True)
    if actual != expected:
        raise AssertionError(label)


def load_sources():
    results = []
    for name, path, pin in PINS:
        raw = path.read_bytes()
        observed = sha256(raw).hexdigest()
        if observed != pin:
            raise AssertionError((name,observed,pin))
        results.append([name,observed])
        module = ModuleType(name)
        sys.modules[name] = module
        exec(compile(raw,str(path),'exec'),module.__dict__)
    return results


def ident(path):
    s = path.stat()
    return [s.st_dev, s.st_ino]


def send(*parts):
    print(json.dumps(parts),flush=True)


def wait_for_parent():
    if input() != 'proceed':
        raise AssertionError('unexpected control')


class ManualMutex:
    """Only the public acquire/release interface. No access to the reader's Store."""
    def __init__(self, lock_pin):
        self.pin, self.fd, self.pause = lock_pin, None, False

    def acquire(self, blocking=True):
        if self.fd is not None:
            raise AssertionError('nested mutex')
        f = (LAB/'shared.lck').open('r+b',buffering=0)
        try:
            st = os.fstat(f.fileno())
            if [st.st_dev,st.st_ino] != self.pin:
                raise AssertionError('lock pin')
            deadline, announced = time.monotonic()+30, False
            while True:
                try:
                    msvcrt.locking(f.fileno(),msvcrt.LK_NBLCK,1)
                    self.fd, f = f, None
                    return True
                except OSError as exc:
                    if exc.errno not in (errno.EACCES,errno.EAGAIN,errno.EDEADLK):
                        raise
                    if not blocking:
                        return False
                    if time.monotonic() > deadline:
                        raise TimeoutError('test synchronization')
                    if not announced:
                        send('busy')
                        announced = True
                    time.sleep(0.01)
        finally:
            if f is not None:
                f.close()

    def release(self):
        f, self.fd = self.fd, None
        try:
            msvcrt.locking(f.fileno(),msvcrt.LK_UNLCK,1)
        finally:
            f.close()
        if self.pause:
            self.pause = False
            send('checked before body')
            wait_for_parent()


@dataclass(frozen=True)
class Fiction:
    generation: int
    writer_id: str = 'manual writer'
    reader_id: str = 'manual reader'


class ManualSource:
    start = 0

    def __init__(self, pins, generation, mode):
        self.events, self.mode, self.g = [], mode, generation
        self.lock = ManualMutex(pins['lock'])
        self.root = LAB/str(generation)
        self.binding = Fiction(generation)
        self.order = NS(binding=self.binding,shape=NS(windows=1))
        self.key = json.dumps(['artificial',11,'actor'])
        self.scope = NS(generation=generation,roster=((self.key,'example'),))
        self.get = sys.modules['reservation29l'].bind(
            self.order,self.scope,mutex=self.lock,source_root=(self.root,*pins[str(generation)]),
            observe=self.observe,reserve=self.reserve,head=self.head,
            from_live=sys.modules['live29j'].from_live)

    def held(self):
        if self.lock.fd is None:
            raise AssertionError('missing short mutex')

    def observe(self):
        self.held()
        independent = Fiction(self.g+1 if self.mode=='wrong_gen' else self.g)
        caller = independent.reader_id if self.mode=='wrong_role' else independent.writer_id
        return independent,caller,not (self.root/'withdrawn').exists()

    def marked(self):
        f = self.root/'p09.source.reserved'
        return f.exists() and file29.stable(f)==file29.token(self.binding)

    def reserve(self, order):
        self.held()
        self.events.append('reserve')
        if order is not self.order or not self.marked():
            raise AssertionError('reserve before mark')
        if self.mode=='pause':
            send('inside reserve',self.marked())
            wait_for_parent()
        return self

    def valid(self, order):
        self.held()
        if self.mode=='gap' and self.events==['reserve','head']:
            # End of the 29K pre-read validity call. Give the other process the lock.
            self.lock.pause = True
        return order is self.order

    def head(self, raw, order):
        self.held()
        self.events.append('head')
        if raw is not self or order is not self.order:
            raise AssertionError('original lease')
        if self.mode=='crash':
            send('before planned exit',self.events,self.marked())
            wait_for_parent()
            os._exit(23)
        return self.g,0,self.key,'example',self.read

    def read(self):
        self.held()
        self.events.append('read')
        row = dict(key=dict(recording_id='artificial',anchor_us=11,center_id='actor'),
                   window_id='example',actions=[object()])
        results = {s:(NS(shape=(1,6,60,5)),NS(shape=(1,6)),NS(shape=(1,))) for s in (1,2,3)}
        refs = tuple((s,NS(windows=[row],sha256=str(s)*64),row,v) for s,v in results.items())
        return dict(key=self.key,window_id='example',slot=0,sources=refs,
                    target_xy=object(),mask30=object(),reason=None,mask_accepted=True,
                    predictions_by_seed=results)

    def release(self):
        self.held()
        self.events.append('return')
        return True

    def withdraw(self):
        if not self.lock.acquire(blocking=False):
            raise AssertionError('mutex spans stream')
        try:
            file29.once(self.root/'withdrawn',b'manual')
        finally:
            self.lock.release()


def participant():
    global file29
    # No child process launches here. The two processes independently load the pinned code.
    loaded = load_sources()
    file29 = sys.modules['file29']
    pins = json.loads(input())
    send('online',os.getpid(),ident(LAB/'shared.lck'),loaded)
    for line in sys.stdin:
        action,g,mode = json.loads(line)
        status = 'ok'
        try:
            if action in ('begin','withdraw'):
                src = ManualSource(pins,g,mode)
            if action=='begin':
                fence = src.get(src.order)
                take = fence.install(src.order)
            elif action=='take':
                item = take()
                if item[:2] != (src.key,'example') or len(item[2]) != 3:
                    raise AssertionError('wrong window')
            elif action=='return':
                if fence.release() is not True:
                    raise AssertionError('incomplete release')
            elif action=='withdraw':
                src.withdraw()
            else:
                raise AssertionError(action)
        except file29.Stop as exc:
            status = str(exc)
        send(status,src.events,src.marked(),src.lock.fd is None)

class Peer:
    def __init__(self, name, errors):
        self.name = name
        self.proc = subprocess.Popen(
            [sys.executable,'-IBS','-X','utf8',str(Path(__file__).resolve()),'manual'],
            stdin=subprocess.PIPE,stdout=subprocess.PIPE,stderr=errors,
            text=True,encoding='utf-8',creationflags=subprocess.CREATE_NO_WINDOW)

    def line(self, data):
        self.proc.stdin.write(data+'\n')
        self.proc.stdin.flush()

    def issue(self, action, g=0, mode='plain'):
        self.line(json.dumps([action,g,mode]))

    def expect(self, label, answer):
        raw = self.proc.stdout.readline()
        if not raw:
            raise AssertionError(('no reply',self.name,label,answer))
        equal(self.name+' '+label,json.loads(raw),answer)

    def evidence(self, label, events, status='ok', mark=True):
        self.expect(label,[status,events,mark,True])


def run():
    hashes = [[n,h] for n,p,h in PINS]
    equal('source hashes',load_sources(),hashes)
    plan = (D/'PLAN_29L.tsv').read_text(encoding='utf-8').splitlines()[1:]
    equal('plan keys',[line.split('\t')[0] for line in plan],
          ['binding','principal','contend','inside','spent','revoked','gap','crash'])
    equal('planned script',{line.split('\t')[-1] for line in plan},
          {sha256(Path(__file__).read_bytes()).hexdigest()})
    LAB.mkdir()
    with (LAB/'shared.lck').open('xb') as lockfile:
        lockfile.write(b'!')
    pins = {'lock':ident(LAB/'shared.lck')}
    for g in (11,12,13,14):
        folder=LAB/str(g)
        folder.mkdir()
        pins[str(g)]=ident(folder)
    print('manual pins',pins,flush=True)
    borrowed = ['reserve']
    first = borrowed+['head']
    delivered = first+['read']
    peers=[]
    with (R/'children_29l.err').open('xb') as errors:
        try:
            for name in ('A','B'):
                p = Peer(name,errors)
                peers.append(p)
                p.line(json.dumps(pins))
                p.expect('start',['online',p.proc.pid,pins['lock'],hashes])
            a,b = peers
            equal('two independent children',len({a.proc.pid,b.proc.pid,os.getpid()}),3)
            for tag,mode,stop in [('binding','wrong_gen','source binding'),
                                  ('principal','wrong_role','source identity')]:
                b.issue('begin',11,mode)
                b.evidence(tag,[],stop,False)

            a.issue('begin',11,'pause')
            a.expect('mark before original provider',['inside reserve',True])
            b.issue('begin',11)
            b.expect('actual contention',['busy'])
            a.line('proceed')
            a.evidence('before first head',borrowed)
            b.evidence('contend',[],'occupied')
            a.issue('take')
            a.evidence('owner continues',delivered)
            b.issue('begin',11)
            b.evidence('inside',[],'occupied')
            a.issue('return')
            a.evidence('owner returned',delivered+['return'])
            b.issue('begin',11)
            b.evidence('spent',[],'occupied')

            for g,kind,events in [(12,'revoked',borrowed),(13,'gap',first)]:
                a.issue('begin',g,kind)
                a.evidence('installed '+kind,borrowed)
                if kind=='gap':
                    a.issue('take')
                    a.expect('header checked',['checked before body'])
                b.issue('withdraw',g)
                b.evidence('withdraw '+kind,[])
                if kind=='gap':
                    a.line('proceed')
                else:
                    a.issue('take')
                a.evidence(kind,events,'withdrawn')
                a.issue('return')
                a.evidence('cleanup '+kind,events+['return'])

            a.issue('begin',14,'crash')
            a.evidence('before planned loss',borrowed)
            a.issue('take')
            a.expect('owner still under lock',['before planned exit',first,True])
            b.issue('begin',14)
            b.expect('contender before exit',['busy'])
            a.line('proceed')
            equal('A planned exit',a.proc.wait(timeout=30),23)
            b.evidence('crash',[],'occupied')
        finally:
            for p in peers:
                p.proc.stdin.close()
            for p in peers:
                p.proc.wait(timeout=40)
                p.proc.stdout.close()
    equal('B normal exit',b.proc.returncode,0)
    equal('child stderr bytes',(R/'children_29l.err').stat().st_size,0)
    print('RESULT: PASS')


if __name__=='__main__':
    if sys.argv[1:]==['manual']:
        participant()
    else:
        with (R/'first_29l.txt').open('x',encoding='utf-8',newline='\n') as log:
            with contextlib.redirect_stdout(log),contextlib.redirect_stderr(log):
                try:
                    run()
                except BaseException:
                    traceback.print_exc()
                    raise
