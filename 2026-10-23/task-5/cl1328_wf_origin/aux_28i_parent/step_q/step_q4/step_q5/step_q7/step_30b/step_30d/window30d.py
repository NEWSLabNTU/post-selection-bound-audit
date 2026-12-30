"""Only loaded by the designated original in-process custodian. No CLI or issuer.
The host verifies this module before load and hands over two already authenticated
bindings, its measured runtime, the eight original source buffers and the separately
accepted 30B observation. These are never supplied by receive() or by a request.
"""
from contextlib import contextmanager
from hashlib import sha256
from pathlib import Path
from types import SimpleNamespace
import ctypes as C
import threading

_PRIOR = 'f772887d8127ce436da84d968c75c61a371c066650613f4c68089b811f7ca3b7'
_ANCHOR = '254581b3b9235b51f2a4e45d1aeb57ab85f1ab06d6d972a29ce280f5cdfeb14d'
_CODES = (
    "f14e30a18b0b802b7444525a081350b41d3133963be2790d50daafd01d9757d3",
    "2f33162562674ff46400d0df35fc34b05b4550f24f6c1cfe5ce5b3eecfa4a273",
    "990f687a81f9fbbb6d2c494005bf95a753b112c7f27f5d5e67e4b39e40249703",
    "57a26a0a966338d0f80cdfefe77e057d58d69f7bd0925c6936cde723490e1070",
    "affe56e774b1148f2c4cc1ef657bf7a9c04337a9f93318fe0ec15edc3ba9214c",
    "83de860919f605cba382efde34023ad2701f870db68de5f3d6f1c6f621f2db8a",
    "e89276a9fb57a17f1ccb8914abb51626cf21e882a96ee3d7c0af747f37db5449",
    "a5056cdb467cb3419b58f86f7aba4bcfeab0c1b8f5e4ccb552a22e7d2cb2e8ff",
)
_HOST = globals().pop('__a23_30d_host__', None)
_LOCK = threading.Lock()
_HOLD = ('HOLD', None, None)
_ACCESS = 0x001200A0       # synchronize, read control, read attributes, traverse
_OPEN = 1                 # NT FILE_OPEN
_OPTIONS = 0x00200021     # directory, synchronous, open reparse point itself
_SHARE_RW = 3             # no FILE_SHARE_DELETE
_SHARE_DELETE = 4
_DELETE = 0x10000
_N = 6


class Block(Exception):
    pass


def need(test,code):
    if not test:
        raise Block(code)


def bound(raw,pin):
    need(type(raw) is bytes and sha256(raw).hexdigest()==pin,'source')
    return raw


def birth(raw):
    lines=bound(raw,_PRIOR).decode('utf8').splitlines()
    need(lines[-2:]==['scope-result observed NEW_EMPTY_ONLY NO_AUTHORITY NO_OPEN_LOAN',
                      'ADMIN_COMPLETE_LOCAL_EMPTY_ONLY'] and
         lines.count('path-class observed HOLD_PARENT')==1,'prior')
    tag='joint-administrative-observation observed '
    obs=[line[len(tag):] for line in lines if line.startswith(tag)]
    need(len(obs)==1 and len(obs[0])==64,'record')
    return obs[0]


class Quiet:
    """Suppress even the low-level identity checks in the original host."""
    @property
    def stream(self):
        return self
    def write(self,text):
        return len(text)
    def flush(self):
        pass
    def __call__(self,key,value,wanted):
        need(type(value) is type(wanted) and value==wanted,'original')


def original():
    # Reuse only the prior definitions. No directory creation or old entry.
    p=Path(__file__).absolute().parent.parent/'anchor30b_r2.py'
    src=bound(p.read_bytes(),_ANCHOR)
    ns=dict(__name__='a23_b_definitions',__file__=str(p))
    exec(compile(src,str(p),'exec',dont_inherit=True),ns)
    a=SimpleNamespace(**ns)
    return (a,)+a.load(Quiet())


def policy(k,access,share,disposition,options):
    need(type(k) is int and 0<=k<_N,'depth')
    need(share & _SHARE_DELETE==0,'share-delete')
    need(share==(_SHARE_RW if k<_N-1 else 0),'sharing')
    need(access==(_ACCESS if k<_N-1 else _ACCESS|4),'access')
    need(disposition==(_OPEN if k else 3),'open-only')
    need(options==(_OPTIONS if k else 0x02200000),'options')


class OpenChain:
    """Only existing directories. Carry the exact share mask to the OS call."""
    def __init__(self,nt,a,stack):
        self.nt,self.a,self.stack=nt,a,stack
        self.handles=[]
        self.policies=[]

    def take(self,k,part):
        nt=self.nt
        need(len(self.handles)==k,'order')
        access=_ACCESS if k<_N-1 else _ACCESS|4
        share=_SHARE_RW if k<_N-1 else 0
        disp=_OPEN if k else 3
        opts=_OPTIONS if k else 0x02200000
        policy(k,access,share,disp,opts)
        if not k:
            need(part==self.a.P.anchor,'volume')
            h=nt.open_root(part,access,share,None,disp,opts,None)
            need(h not in (None,nt.H(-1).value),'drive-open')
            self.stack.callback(nt.close,h)
        else:
            part=self.a.component(part)
            buf=C.create_unicode_buffer(part)
            text=nt.Name(len(part.encode('utf-16-le')),C.sizeof(buf),C.addressof(buf))
            obj=nt.Attrs(C.sizeof(nt.Attrs),self.handles[-1],C.pointer(text),0x40,None,None)
            result,io=nt.H(),nt.IO()
            status=nt.create(nt.ref(result),access,nt.ref(obj),nt.ref(io),
                             None,0,share,disp,opts,None,0)
            need(status==0,'open-existing-'+str(k))
            self.stack.callback(nt.close,result)
            need(io.information==1,'not-opened')
            h=result.value
        self.handles.append(h)
        self.policies.append((access,share,disp,opts))
        self.a.validate_chain(tuple(self.a.observe(nt,v) for v in self.handles),k+1)


class Standard(C.Structure):
    _fields_=[('allocated',C.c_int64),('size',C.c_int64),('links',C.c_uint32),
              ('pending',C.c_ubyte),('directory',C.c_ubyte)]


def metadata(nt,h):
    # Query only granted access (8) and FileStandardInformation (5).
    query=nt.api(nt.N,'NtQueryInformationFile',nt.L,nt.H,C.POINTER(nt.IO),nt.H,nt.U,nt.U)
    access=nt.U()
    std=Standard()
    for item,kind in ((access,8),(std,5)):
        io=nt.IO()
        rc=query(h,nt.ref(io),nt.ref(item),C.sizeof(item),kind)
        need(rc==0 and io.information>= (4 if kind==8 else 22),'query-'+str(kind))
    return access.value,std.pending,std.directory


def enforce(a,identity,who,rules,prior,policies,infos):
    need(len(policies)==len(infos)==_N,'incomplete')
    a.validate_chain(identity,_N)
    for k,((access,share,disp,opts),(granted,pending,folder)) in enumerate(zip(policies,infos)):
        policy(k,access,share,disp,opts)
        need(granted & access==access and not granted & _DELETE,'not-held')
        need(pending==0 and folder==1,'pending-or-type')
    a.bind_prior(identity,who,rules,prior)
    # This particular 30B object is still on long-term hold. Do not admit
    # different observations under either a synthetic or a more lenient rule.
    need(not a.no_parent_signal(rules),'parent-class')


class Interval:
    def __init__(self,mods,prior,required):
        self.a,self.nt,self.cu,self.loan=mods
        self.prior=prior
        self.required=required
        self.stack=self.a.CheckedStack()
        self.opens=OpenChain(self.nt,self.a,self.stack)
        self.points=[]
        self.active=False

    def verify(self,stage):
        need(self.active,'inactive')
        nt,a=self.nt,self.a
        hs=tuple(self.opens.handles)
        need(len(hs)==len(set(hs))==_N,'handles')
        identity=tuple(a.observe(nt,h) for h in hs)
        rules=tuple(a.parent_acl(nt,h,self.sid) for h in hs[:-1])
        infos=tuple(metadata(nt,h) for h in hs)
        enforce(a,identity,self.label,rules,self.prior,tuple(self.opens.policies),infos)
        key=identity[-1][0]
        need(self.required is None or key==self.required,'independent-object')
        self.cu.bind(nt,hs[-1],self.sid,key)
        self.loan._match(nt,hs[-1],key)
        if self.points:
            need(self.first==(identity,rules,infos,hs),'changed')
        else:
            self.first=identity,rules,infos,hs
        self.points.append((stage,len(hs),sum((p[1]&_SHARE_DELETE)==0 for p in self.opens.policies),
                            sum(info[1] for info in infos)))
        return hs[-1],key

    @contextmanager
    def holding(self):
        need(not self.active and not self.opens.handles,'reused')
        try:
            with self.stack as keep:
                # Keep the primary identity backing buffer alive through the very last comparison.
                token,self.sid,self.label=self.nt.my_user(keep)
                parts=self.a.P.parts+(self.a.leaf_for(self.label),)
                need(len(parts)==_N,'chain')
                for k,part in enumerate(parts):
                    self.opens.take(k,part)
                self.active=True
                root,key=self.verify('bound')
                try:
                    yield root,key
                finally:
                    self.verify('before-release')
        finally:
            self.active=False
        need(self.stack.registered==self.stack.released==_N+1,'close-count')


def source_set(src):
    need(type(src) is tuple and len(src)==len(_CODES),'bundle')
    for b,pin in zip(src,_CODES):
        bound(b,pin)


def finished(reply):
    need(type(reply) is tuple and len(reply)==3,'result')
    label,events,has=reply
    need(label=='RESTRICTED_WIRE_ONLY' and type(has) is bool,'restricted')
    need(type(events) is tuple and len(events)==4 and
         all(type(x) is int and x==0 for x in events[2:]),'wait')


def receive(*,decision,custody,submission,original_order,active_script,reader,request,image):
    """The original authenticated host calls this once. No name or raw handle input."""
    global _HOST
    try:
        with _LOCK:
            host,_HOST=_HOST,None
        need(type(host) is tuple and len(host)==5,'host')
        public,local,runtime,src,receipt=host
        source_set(src)
        prior=birth(receipt)
        need(type(public) is type(local) is tuple and len(public)==len(local)==8,'authorities')
        need(type(runtime) is str and public[5:]==(_CODES[0],_CODES[6],runtime),'runtime')
        need((public[0],public[3])==local[1:3],'transaction')
        need(type(local[4]) is tuple and len(local[4])==3 and
             all(type(i) is int for i in local[4]),'custodian')
        bound(decision,public[0])
        bound(custody,local[0])
        bound(submission,public[4])
        session=Interval(original(),prior,local[4])
        with session.holding() as (h,key):
            # Only the verified entry gets the held original. It loans a duplicate
            # to the existing loader until wait, closure and rebind are finished.
            q=dict(__name__='a23_retained_30d',__file__=__file__,
                   __a23_q4_host__=(public,local,runtime,h,src[:7]))
            try:
                exec(compile(src[7],'<approved held_q4>','exec',dont_inherit=True),q)
                session.verify('before-receive')
                result=q['receive'](decision=decision,custody=custody,submission=submission,
                    original_order=original_order,active_script=active_script,
                    reader=reader,request=request,image=image)
                need(q['_HOST'] is None,'unclaimed')
                finished(result)
                session.verify('after-closed-and-returned')
            finally:
                q['_HOST']=None
                q.pop('__a23_q4_host__',None)
        return result
    except BaseException:
        return _HOLD
