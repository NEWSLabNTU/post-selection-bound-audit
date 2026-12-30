"""30B. Local non-label root only. No receiver, registration, account lookup or transport."""
from contextlib import ExitStack, contextmanager
from hashlib import sha256
from pathlib import Path
from types import SimpleNamespace
import ctypes as C
import json
import sys

T = Path('D:/Codex/2026-10-23/task-5')
P = T/'cl1328_wf_origin'
D = T/'cl1328_wf_origin/aux_28i_parent/step_q/step_q4/step_q5/step_q7/step_30b'
FIXED = (
    ('cl1328_wf_origin/custody_probe39/handles39.py', '83de860919f605cba382efde34023ad2701f870db68de5f3d6f1c6f621f2db8a'),
    ('cl1328_wf_origin/aux_parent_direct28/custody28.py', 'affe56e774b1148f2c4cc1ef657bf7a9c04337a9f93318fe0ec15edc3ba9214c'),
    ('cl1328_wf_origin/aux_28i_parent/step_q/step_q4/held_q4.py', 'a5056cdb467cb3419b58f86f7aba4bcfeab0c1b8f5e4ccb552a22e7d2cb2e8ff'),
    ('cl_mainline_coord_resume_20261226/takeover/ENGINEERING_PREP_30B.md', 'b15fe7c166ef0deacb9513308c6442f218681a38ea9e9da34a9e7138d551dbd8'),
    ('cl_mainline_coord_resume_20261226/takeover/CLAIMS_ENGINEERING_PREP_30B.txt', '00350c1da232144a260c961a9df6ef024281d03f2a64844348daa44b3f1fae9e'),
)


class Stop(Exception):
    pass


def need(value, reason):
    if not value:
        raise Stop(reason)


def module(src, origin, **options):
    g = dict(__name__='local_30b_only', __file__=str(origin), **options)
    exec(compile(src, str(origin), 'exec', dont_inherit=True), g)
    return SimpleNamespace(**g)


def load(out):
    need(sys.platform=='win32' and sys.flags.isolated and sys.flags.dont_write_bytecode
         and sys.flags.utf8_mode and Path(__file__).absolute()==D/'anchor30b_r2.py'
         and Path.cwd()==T, 'execution-boundary')
    parts=[]
    for i,(name,pin) in enumerate(FIXED):
        raw=(T/name).read_bytes()
        out('fixed_'+str(i),sha256(raw).hexdigest(),pin)
        parts.append(raw)
    out('order-receipt',parts[-1].decode('utf-8-sig').splitlines()[1],
        'draft sha256 after fill: '+FIXED[-2][1])
    out('order-verdict',parts[-1].decode('utf-8-sig').splitlines()[-1],'RESULT: PASS')
    # PC41 native() uses this exact prefix. Retain the original checks and log codes.
    prefix,sep,_=parts[0].partition(b'def writer(')
    need(sep, 'native-cut')
    nt=module(prefix,T/FIXED[0][0],f=out.stream)
    cu=module(parts[1],T/FIXED[1][0])
    loan=module(parts[2],T/FIXED[2][0])
    need(loan._HOST is None,'no-live-host')
    return nt,cu,loan


def leaf_for(label):
    # Single choice. Not an instance or a reserved number. Never print or store the label.
    return 'holder_'+sha256(('local-ancestor/'+FIXED[-2][1]+'/'+label).encode()).hexdigest()[:40]


def component(leaf):
    # Only the components fixed before this observation are ever accepted.
    need(type(leaf) is str and leaf and leaf not in ('.','..') and len(leaf)<=120
         and all(c.isascii() and (c.isalnum() or c in '_-.') for c in leaf)
         and not leaf.endswith('.'), 'single-name')
    return leaf


def validate_chain(rows, depth):
    need(type(rows) is tuple and len(rows)==depth, 'chain-length')
    keys=[]
    for key,created,attributes,handle_flags in rows:
        need(attributes & 0x410 == 0x10 and not handle_flags & 1,'directory-or-link')
        need(len(key)==3 and all(type(i) is int and 0<=i<2**32 for i in key)
             and any(key[1:]) and created>0,'object')
        need(not keys or keys[0][0]==key[0], 'cross-volume')
        need(key not in keys, 'identity-repeat')
        keys.append(key)
    return tuple(keys)


def allow_risk(rows,owner_other):
    # Not an effective access simulation. Record explicit/applicable grants separately.
    # rows: ACE type, flags, mask, self/system/admin/other. No identity leaves this function.
    flags=set()
    if owner_other:
        flags.add('other-owner')
    for kind,inherit,rights,group in rows:
        if inherit & 8:             # inherit only
            continue
        if kind==1:
            flags.add('deny-present')
            continue
        if kind!=0:
            flags.add('special-ace')
            continue
        if group in ('system','admin'):
            flags.add('system-or-admin')
        if group!='other':
            continue
        if rights & 0x10000000:     # generic all
            flags.add('generic-all')
        if rights & 0x00010000:
            flags.add('delete-self')
        if rights & 0x40:
            flags.add('delete-child')
        if rights & 0x000C0000:
            flags.add('owner-or-dacl')
        if rights & 0x40000110:
            flags.add('attribute-write')
        if rights & 0x40000006:
            flags.add('can-create')
    return tuple(sorted(flags))


def parent_acl(nt,h,sid):
    owner,acl,sd=nt.H(),nt.H(),nt.H()
    rc=nt.get_sd(h,1,5,nt.ref(owner),None,nt.ref(acl),None,nt.ref(sd))
    need(rc==0,'parent-descriptor')
    try:
        known=nt.api(nt.A,'IsWellKnownSid',nt.L,nt.H,nt.L)
        def classify(pointer):
            if nt.same_sid(pointer,sid):
                return 'self'
            if known(pointer,22):
                return 'system'
            if known(pointer,26):
                return 'admin'
            return 'other'
        need(owner.value,'parent-owner')
        own=classify(owner.value)
        if not acl.value:
            return own,('null-dacl',)
        sizes=nt.AclInfo()
        need(nt.acl_info(acl,nt.ref(sizes),C.sizeof(sizes),2),'parent-acl')
        rows=[]
        for j in range(sizes.count):
            ptr=nt.H()
            need(nt.get_ace(acl,j,nt.ref(ptr)),'parent-rule')
            a=nt.Head.from_address(ptr.value)
            need(a.size>=8,'parent-ace-size')
            if a.kind==0:
                need(a.size>=16,'parent-allow-size')
            rows.append((a.kind,a.flags,a.rights,classify(ptr.value+8) if a.kind==0 else 'unknown'))
        return own,allow_risk(rows,own=='other')
    finally:
        nt.free(sd)


def observe(nt,h):
    info=nt.info(h)
    flags=nt.U()
    need(nt.handle_info(h,nt.ref(flags)),'flags')
    key=(info.volume,info.id_hi,info.id_lo)
    created=info.times[0] | info.times[1]<<32
    return key,created,info.attributes,flags.value


def proof(ancestry,account,rules):
    # Whole-observation equality tag only. No raw SID, handle, ID, filename or separate hashes.
    obj=['local-30b/empty-birth',FIXED,account,
         [(list(key),birth) for key,birth,_,_ in ancestry],rules]
    return sha256(json.dumps(obj,ensure_ascii=True,separators=(',',':')).encode()).hexdigest()


def bind_prior(ancestry,account,rules,expected):
    need(type(expected) is str and proof(ancestry,account,rules)==expected,'changed-observation')


def remember(stack,nt,h):
    stack.callback(nt.close,h)
    return h


def relative(nt,parent,leaf,stack,*,add_child=False,exclusive=False):
    # FILE_OPEN only for one already specified component. Never issue a list query.
    buf=C.create_unicode_buffer(component(leaf))
    name=nt.Name(len(leaf.encode('utf-16-le')),C.sizeof(buf),C.addressof(buf))
    attrs=nt.Attrs(C.sizeof(nt.Attrs), parent,C.pointer(name),0x40,None,None)
    h,io=nt.H(),nt.IO()
    access=0x001200A0 | (4 if add_child else 0)
    status=nt.create(nt.ref(h),access,nt.ref(attrs),nt.ref(io),None,0,
                     0 if exclusive else 3,1,0x00200021,None,0)
    need(status==0,'open-component-%08x'%(status & 0xffffffff))
    remember(stack,nt,h.value)
    need(io.information==1, 'open-only')
    return h.value


def chain(nt,stack,sid,out):
    drive=nt.open_root(P.anchor,0x001200A0,3,None,3,0x02200000,None)
    need(drive not in (None,nt.H(-1).value),'drive')
    held=[remember(stack,nt,drive)]
    names=P.parts[1:]
    validate_chain((observe(nt,drive),),1)
    for j,name in enumerate(names):
        held.append(relative(nt,held[-1],name,stack,add_child=(j==len(names)-1)))
        validate_chain(tuple(observe(nt,x) for x in held),j+2)
    identity=tuple(observe(nt,x) for x in held)
    out('retained-ancestor-count',len(held),len(P.parts))
    acl=tuple(parent_acl(nt,x,sid) for x in held)
    return tuple(held),identity,acl


def stable(nt,sid,held,original,rules):
    current=tuple(observe(nt,x) for x in held)
    validate_chain(current,len(P.parts))
    need(current==original and tuple(parent_acl(nt,h,sid) for h in held)==rules,'parents-changed')


def assess(nt,cu,loan,sid,held,ancestry,rules,h,identity,label):
    cu.bind(nt,h,sid,identity)
    one=observe(nt,h)
    need(validate_chain(ancestry+(one,),len(P.parts)+1)[-1]==identity,'root')
    with loan._loan(nt,h,identity) as copy:
        cu.bind(nt,copy,sid,identity)
        need(observe(nt,copy)==one,'duplicate')
        stable(nt,sid,held,ancestry,rules)
    cu.bind(nt,h,sid,identity)
    need(observe(nt,h)==one,'revoke')
    return proof(ancestry+(one,),label,rules)


def no_parent_signal(flags):
    # No assertion of lasting safety under a path with possible mutation by others.
    risky={'generic-all','delete-self','delete-child','owner-or-dacl','attribute-write',
           'other-owner','special-ace','null-dacl'}
    return not any(risky.intersection(items) for _,items in flags)


@contextmanager
def retained_for_original(nt,cu,loan,out,accepted_observation):
    """Later, original host only. No business entry. May receive only an independent
    authorized original birth proof and measured modules. Not invoked by this order.
    Retain all originals while that host is responsible, beyond its exit verification.
    """
    with CheckedStack() as keep:
        token,sid,label=nt.my_user(keep)
        held,ancestry,rules=chain(nt,keep,sid,out)
        h=relative(nt,held[-1],leaf_for(label),keep,add_child=True,exclusive=True)
        view=observe(nt,h)
        validate_chain(ancestry+(view,),len(P.parts)+1)
        bind_prior(ancestry+(view,),label,rules,accepted_observation)
        cu.bind(nt,h,sid,view[0])
        loan._match(nt,h,view[0])
        need(no_parent_signal(rules),'HOLD_PARENT')
        try:
            yield h,view[0]
        finally:
            stable(nt,sid,held,ancestry,rules)
            cu.bind(nt,h,sid,view[0])
            loan._match(nt,h,view[0])


class CheckedStack(ExitStack):
    """The original functions register only CloseHandle callbacks."""
    def __init__(self):
        super().__init__()
        self.registered=self.released=0

    def callback(self,fn,h):
        self.registered+=1
        def checked():
            need(fn(h), 'close')
            self.released+=1
        return ExitStack.callback(self,checked)


def prepare(out):
    # This is the only call that can create the approved empty ancestor.
    nt,cu,loan=load(out)
    out('scope','local-empty-only','local-empty-only')
    with CheckedStack() as keep:
        token,sid,label=nt.my_user(keep)
        out('current-principal-in-memory',bool(token and sid and label),True)
        held,ancestry,rules=chain(nt,keep,sid,out)
        out('fixed-chain-and-distinct-ids',len(validate_chain(ancestry,5)),5)
        for i,(owner,items) in enumerate(rules):
            out.observe('parent-'+str(i),owner,items)
        # This reports the original path risk, never authorizes a business action.
        out.observe('path-class', 'NO_SIGNAL' if no_parent_signal(rules) else 'HOLD_PARENT')
        stable(nt,sid,held,ancestry,rules)
        name=component(leaf_for(label))
        out('relative-one-component',cu.component(name)==name,True)
        with CheckedStack() as birth:
            h,key=cu.fresh(nt,held[-1],sid,label,name,True,birth)
            out('unique-protected-directory-at-birth',nt.secure(h,sid,True),True)
            stamp=assess(nt,cu,loan,sid,held,ancestry,rules,h,key,label)
            out('original-after-borrow-and-revocation',observe(nt,h)[0]==key,True)
        out('birth-handle-released',(birth.registered,birth.released),(1,1))
        with CheckedStack() as check_back:
            h=cu.metadata(nt,held[-1],sid,name,True,key,check_back)
            other=observe(nt,h)
            validate_chain(ancestry+(other,),6)
            bind_prior(ancestry+(other,),label,rules,stamp)
            out('metadata-rebind-no-list',other[0]==key,True)
            stable(nt,sid,held,ancestry,rules)
            out('parents-after',tuple(observe(nt,x) for x in held)==ancestry,True)
            cu.bind(nt,h,sid,key)
    out('rebind-handle-released',(check_back.registered,check_back.released),(1,1))
    out('parents-and-self-query-released',(keep.registered,keep.released),(6,6))
    out.observe('joint-administrative-observation',stamp)
    out.observe('scope-result','NEW_EMPTY_ONLY','NO_AUTHORITY','NO_OPEN_LOAN')
