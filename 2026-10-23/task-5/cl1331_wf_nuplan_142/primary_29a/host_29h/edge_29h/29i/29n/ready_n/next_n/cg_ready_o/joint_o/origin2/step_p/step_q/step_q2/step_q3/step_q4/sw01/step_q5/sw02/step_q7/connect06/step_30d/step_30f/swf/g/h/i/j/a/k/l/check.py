"""Host scheduling addition only. Pure frames, inert identity tuples and empty local work."""
import ast
import hashlib
import json
from pathlib import Path
import struct
import sys
from threading import Barrier, Event, get_ident
import time
from types import ModuleType

here = Path(__file__).parent
names = ['check.py','schedule.py','refs.json','records/plan.txt']
def sha(data):
    return hashlib.sha256(data).hexdigest()

def check(name, observed, expected):
    print(name,'observed',observed,'expected',expected)
    if observed != expected:
        raise AssertionError(name)

def reject(name, action, kind=ValueError):
    try:
        action()
    except kind as ex:
        check(name,type(ex).__name__,kind.__name__)
        return
    check(name,'returned',kind.__name__)

def defined(name,source):
    mod=ModuleType(name)
    exec(compile(source,name+'.py','exec',dont_inherit=True),vars(mod))
    return mod

def inside(raw,name):
    f, = [n for n in ast.walk(ast.parse(raw)) if isinstance(n,ast.FunctionDef) and n.name==name]
    return f

def sequence(raw,func,items):
    text=ast.unparse(inside(raw,func))
    there=-1
    for item in items:
        there=text.find(item,there+1)
        if there<0:
            raise ValueError(item)
    return True

def structure(files,source,host):
    order=["control.read(scope, 'reserved')",'member.begin(', 'pid = member.pid',
           'who = dict(scope=scope, pid=pid)',"mark('launched', who)",'listener.accept()',
           "observer.read(scope, 'worker_pid')",'member.join()', 'rc = member.exitcode',
           "_event(scope, control, 'close'",'control.commit(', 'member.finish()']
    before=files[8823]
    check('1 actual supervisor sequence',sequence(before,'supervise06',order),True)
    prefix,label,rest=before.partition(b"mark('launched',who)")
    check('1 ordinary label in original',bool(label),True)
    reject('1 changed marker',lambda:sequence(prefix+b"mark('other',who)"+rest,'supervise06',order))
    check('1 original spawn',sequence(files[8733],'begin',['self.start()', 'self._owned = (os.getpid(), self.pid']),True)
    check('1 control origin',sequence(source,'read',['self.control.read(', "name == 'reserved'",
         'self.once.acquire(False)', 'self.run = Run(', 'self.listener = arm(']),True)
    check('1 service ready before forwarding',sequence(source,'arm',
         ['Launch(', 'listener.bind(', 'listener.listen(1)', 'run.begin(']),True)
    check('1 parent only',sequence(ast.unparse(next(n for n in ast.parse(source).body if isinstance(n,ast.ClassDef) and n.name=='Launch')),'__init__',
         ["role == 'parent'",'self.root = self.supervisor.Root','self.path.lstat()']),True)
    check('1 source of identity',sequence(source,'identify',
         ['self.supervisor._read(self.root, MARKER)','self.peer = peer_tuple(', 'self.codec.check_peer(']),True)
    contacts, = [n for n in ast.walk(inside(source,'serve')) if isinstance(n,ast.For)]
    check('1 two contacts in order',ast.literal_eval(contacts.iter),(0,1))
    check('1 before first packet',sequence(source,'serve',
         ['for contact in', 'listener.accept()', 'launch.identify(', 'session = bind(',
          'relay(', 'serial += 1', 'sock.recv(1)']),True)
    check('1 channel order',sequence(source,'relay',
         ['codec.recv_frame(', 'classify(', 'exchange(contact, raw)', 'codec.response(', 'codec.send_frame(']),True)
    check('1 terminate on failure',sequence(source,'begin',
         ['task()', 'self.failed.set()', 'self.stop.set()', 'self.revoked.set()', 'self.done.set()']),True)
    check('1 original deadline and grace',sequence(source,'read',['Run(self.lifetime, self.grace, self.revoked)']),True)
    check('1 guarded terminal observations',sequence(ast.unparse(next(n for n in ast.parse(source).body if isinstance(n,ast.ClassDef) and n.name=='Schedule')),'active',
         ['self.guard()', "stage in ('close', 'commit')", 'self.run.wait()', 'self.control.active(', 'self.guard()']),True)
    check('1 closure before commit',sequence(source,'commit',['self.run.wait()', 'self.control.commit(']),True)
    peer=inside(files[9152],'exchange')
    check('1 CL812 two-argument handler',[arg.arg for arg in peer.args.args],['self','contact','payload'])
    check('1 pinned worker and main',[host.WORKER,host.MAIN],[sha(files[9111]),sha(files[9112])])
    check('1 pinned codec/attach/manager',[host.POLICY,host.ATTACH,host.MANAGER],
          [sha(files[k]) for k in (9609,9006,8967)])
    called=[ast.unparse(node.func) for node in ast.walk(ast.parse(source)) if isinstance(node,ast.Call)]
    check('1 only manager entry',called.count('attach.launch'),1)
    check('1 no direct process/role or business calls',sorted(set(n.split('.')[-1] for n in called)
          & set('spawn Popen terminate kill dispatch _mark _once supervise06 worker06 boot06 run_path read_direct'.split())),[])
    check('1 no replacement of existing modules',[ast.unparse(t) for t in ast.walk(ast.parse(source))
          if isinstance(t,ast.Subscript) and isinstance(t.ctx,ast.Store)],[])

def shapes(host,codec):
    # Opaque placeholders have no registered task, ticket, credential or owner.
    scope=codec.wire({'test':0})
    mark=codec.wire({'scope':{'test':0},'pid':31})
    kernel=struct.pack('3i',31,3,4)
    def compare(raw=mark,ids=(3,4),who=kernel):
        return host.peer_tuple(codec,scope,raw,30,ids,who)
    check('2 equality of inert fields',compare(),(31,3,4))
    reject('2 changed pid',lambda:compare(who=struct.pack('3i',32,3,4)))
    reject('2 changed uid',lambda:compare(ids=(5,4)))
    reject('2 changed gid',lambda:compare(ids=(3,5)))
    reject('2 changed scope',lambda:compare(raw=codec.wire(dict(scope={'test':1},pid=31))))
    reject('2 changed layout',lambda:compare(raw=mark+b' '))
    def msg(i,op,args):
        return codec.wire(codec.pack([host.SEED,31,30,i,op,args]))
    def frame(raw,contact,number):
        return host.classify(codec,raw,31,30,contact,number)
    zero=msg(0,'packet',[])
    check('3 software request only',frame(zero,0,0),False)
    reject('3 wrong contact',lambda:frame(zero,1,0))
    reject('3 wrong serial',lambda:frame(zero,1,1))
    check('3 second connection first operation',frame(msg(1,'attest_loaded',[b'']),1,1),False)
    reject('3 role order',lambda:frame(msg(1,'attest_origins',[b'']),1,1))
    reject('3 repeated packet',lambda:frame(msg(2,'packet',[]),1,2))
    reject('3 wrong member',lambda:frame(msg(3,'inputs',[host.SEED+1]),1,3))
    reject('3 response not for request',lambda:codec.response(codec.reply(zero,b''),zero+b' '))
    check('3 final opcode only',frame(msg(4,'confirm',['RETURN',None,None]),1,4),True)
    check('3 no early end',frame(msg(4,'confirm',['START',None,None]),1,4),False)

def empty_work(host):
    rendezvous=Barrier(2,timeout=5)
    progress=Event()
    owner=get_ident()
    progress_ids=[]
    def empty():
        rendezvous.wait()
        progress_ids.append(get_ident()!=owner)
        progress.set()
    first=host.Run(10,5,Event())
    try:
        first.begin(empty)
        rendezvous.wait()
        check('4 parent waiting, separate work',progress.wait(5),True)
        first.wait()
        check('4 thread separation',progress_ids,[True])
        reject('4 repeat',lambda:first.begin(empty))
    finally:
        first.close()
    check('4 no remaining helper',first.thread.is_alive(),False)
    def lost():
        raise EOFError('inert loss')
    failed=host.Run(10,5,Event())
    try:
        failed.begin(lost)
        check('4 loss propagated',failed.done.wait(5) and failed.failed.is_set() and failed.revoked.is_set(),True)
        reject('4 no acceptance after loss',failed.wait)
    finally:
        failed.close()
    cancel=Event()
    entry=Event()
    task=host.Run(10,5,cancel)
    def withdrawing():
        entry.set()
        cancel.wait(5)
    try:
        task.begin(withdrawing)
        check('4 entered',entry.wait(5),True)
        cancel.set()
        check('4 cancellation observed',task.done.wait(5) and task.failed.is_set(),True)
        reject('4 withdrawal',task.wait)
    finally:
        task.close()
    expired=host.Run(10,5,Event())
    expired.deadline=time.monotonic()-1
    reject('4 no start after expiry',lambda:expired.begin(empty),TimeoutError)
    check('4 no extra thread',expired.thread,None)

def main():
    check('args',len(sys.argv)-1,len(names))
    pins=dict(zip(names,sys.argv[1:]))
    rows={k:(here/k).read_bytes() for k in names}
    for k,h in pins.items():
        check('start '+k,sha(rows[k]),h)
    files={}
    for n,p,h in json.loads(rows['refs.json'])['rows']:
        if n in (8733,8823,9111,9112,9152,9006,8967,9609):
            files[n]=Path(p).read_bytes()
            check('input '+str(n),sha(files[n]),h)
    source=rows['schedule.py']
    host=defined('schedule',source)
    codec=defined('policy',files[9609])
    structure(files,source,host)
    shapes(host,codec)
    empty_work(host)
    for k,h in pins.items():
        check('end '+k,sha((here/k).read_bytes()),h)
    print('PASS ordinary code, in-memory structure and data-free concurrent work only')

if __name__=='__main__':
    main()
