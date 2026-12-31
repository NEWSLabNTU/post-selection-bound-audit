"""Single independent administrative observer for the original DenseTNT keeper.
No CLI, business lock, slot use, retries, process monitoring loop or recovery.
Only after separate dispatch to the original holder after the business has returned.
All inputs, errors, original bytes and the exit records remain in owner custody.
"""
import contextlib, hashlib, json, sys, subprocess, time
from pathlib import Path
D=Path(__file__).resolve().parent
ADAPTER='19faaf11f70238124d2d80473900bbd01f161dd05f9a32475e2037615a07117d'
def need(q,k):
    if not q:raise ValueError(k)
def sha(data):
    return hashlib.sha256(data).hexdigest()
def original(path,digest):
    need(path==path.resolve(),'canonical')
    data=path.read_bytes()
    need(sha(data)==digest,'identity')
    return data
original(D/'reader_exit31b.py',ADAPTER)
sys.path.insert(0,str(D))
import reader_exit31b as reader
need(Path(reader.__file__)==D/'reader_exit31b.py','adapter')
a=reader.a
p,x,j=a.p,a.x,a.j
LABEL=reader.LABEL
need(LABEL=='P12_DT_31B01_EXIT','operation')
def home(user):
    r=p.private_root(user)
    return r.with_name(r.name+'_exit_31b01')

@contextlib.contextmanager
def held_tree(user,create=False):
    # Same volume and protected ancestry. Never open or lock the business directory.
    a.z.flags()
    root=home(user)
    with contextlib.ExitStack() as stack:
        ids=[stack.enter_context(p.held(parent)) for parent in reversed(root.parents)]
        if create:p.folder(root,user)
        ids.append(stack.enter_context(p.held(root,user)))
        if create:p.folder(root/'ssh_log',user)
        ids.append(stack.enter_context(p.held(root/'ssh_log',user)))
        need(len(set(ids))==len(ids) and all(v[0]==ids[0][0] for v in ids),'chain')
        yield root,ids

def base(root,ids,key,entry):
    return p.jsonb(dict(operation=LABEL,attempt=a.ATTEMPT,wrapper=j.BASE,chain=ids,link=key,
                        adapter=ADAPTER,remote=reader.REMOTE,entry=entry,serial=1))
def unchanged(entry):
    original(Path(__file__),entry)
    original(D/'reader_exit31b.py',ADAPTER)
    original(D/'status_exit31b.py.in',reader.REMOTE)
    original(reader.B/'binding_31b.py',reader.PREP)
    original(a.D/'port_31b.py',reader.b.ENTRY)
    need(a.code()==a.pins,'frozen')

def stage_local(entry):
    """Create one distinct protected PC audit instance. No request or sequence."""
    unchanged(entry)
    user=p.s.owner()
    body=original(a.T/'cl131_post_seed2_tools/phase_b/ssh_log.py',j.BASE)
    with held_tree(user,True) as (root,ids):
        key=p.write(root/'ssh_log.py',body,user)
        p.write(root/'prepared.json',base(root,ids,key,entry),user)
        p.folder(root/'records',user)

@contextlib.contextmanager
def available(entry):
    user=p.s.owner()
    with held_tree(user) as (root,ids),x.exclusive(root/'prepared.json',user) as raw,\
         p.held(root/'ssh_log.py',user,False) as key,p.held(root/'records',user):
        need(raw==base(root,ids,key,entry),'owner-role')
        unchanged(entry)
        original(root/'ssh_log.py',j.BASE)
        x.history(root/'ssh_log',user,0)
        need(all(not (root/n).exists() for n in ('issued.json','REQUEST_EXIT.sh','unresolved.json',
             'outer.out','outer.err','wait.json','observation.json','witness.json')),'used')
        yield root,user

def review(*,entry,inputs):
    """Only for authenticated current control. Returns the original command privately."""
    with available(entry):
        return reader.prepare(**inputs)

def on_shift(*,entry,inputs,doc,proof,order_pin,proof_pin,request_pin,timeout,cmd,accept,returned):
    """Original holder authenticates the returned business, approved administrative
    request and independent window against this direct order. No self-issuance.
    Keep the assignment, credentials and held permissions current until invocation.
    """
    returned()
    scope=a.page(doc,proof,order_pin,proof_pin)
    need('P12_DT_31B_EXIT_AUDIT01' in scope and 'exit-admin' in scope and
         '180' in scope and 'wait' in scope,'grant')
    need(LABEL in scope and type(timeout) is int and timeout==180 and j.digest(request_pin),'dispatch')
    with available(entry) as (root,user):
        need(j.sha(cmd)==request_pin,'request')
        argv=(sys.executable,'-IB',str(root/'ssh_log.py'),j.HOST,'--script',
              str(root/'REQUEST_EXIT.sh'),'--timeout',str(timeout))
        record=j.wire(dict(label=LABEL,order=order_pin,claims=proof_pin,entry=entry,
                   wrapper=j.BASE,request=request_pin,control=inputs['control_pin'],
                   generation=inputs['generation'],slot=reader.OBSERVATION_KEY,timeout=timeout))
        returned()
        p.write(root/'issued.json',record,user)
        p.write(root/'REQUEST_EXIT.sh',cmd,user)
        with p.held(root/'REQUEST_EXIT.sh',user,False):
            original(root/'REQUEST_EXIT.sh',request_pin)
            need(x.read(root,user,'issued.json')==record,'issue')
            returned()
            try:
                ret=subprocess.run(argv,shell=False,check=False,stdin=subprocess.DEVNULL,
                                   stdout=subprocess.PIPE,stderr=subprocess.PIPE)
            except BaseException:
                p.write(root/'unresolved.json',j.wire(dict(state='unknown')),user)
                raise
        p.write(root/'outer.out',ret.stdout,user)
        p.write(root/'outer.err',ret.stderr,user)
        p.write(root/'wait.json',j.wire(dict(outer=ret.returncode)),user)
        groups,idx=x.history(root/'ssh_log',user,1)
        need(not ret.stderr and x.read(root,user,'outer.out')==ret.stdout and
             x.read(root,user,'outer.err')==ret.stderr,'streams')
        item,detail=accept(authorized_request_pin=request_pin,outer=ret.returncode,
                           group=groups[0],raw_index=idx)
        need(item['key']==a.index() and item['control']==inputs['control_pin']
             and item['generation']==inputs['generation'],'link')
        p.write(root/'witness.json',j.wire(detail),user)
        p.write(root/'observation.json',j.wire(item),user)
        m=json.loads(groups[0]['meta.json'])
        return LABEL,'EXIT_VERIFIED_IN_CUSTODY',m['start'],m['end']

