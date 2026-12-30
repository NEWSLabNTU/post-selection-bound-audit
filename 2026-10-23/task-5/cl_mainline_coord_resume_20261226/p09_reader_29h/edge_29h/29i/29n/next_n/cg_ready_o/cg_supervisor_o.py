"""Dedicated private supervisor and worker API. No CLI or access provider.
See INTERFACE_O.txt. Both loaders and all evidence stay inside trusted custody.
"""
from dataclasses import asdict, dataclass
from hashlib import sha256
import json
from multiprocessing.process import BaseProcess
import os
from pathlib import Path
import re
import stat

SEEDS = (20261006, 20261007, 20261008)
ARM = 'Wayformer.nuPlan.dev.CG(F0).v1'
PROGRAM = '7c33b337283449fda040972c7aa44bc34f882b60f4eaf7759802460784cc0ae6'
COMMON = ('scope','registration','program','runtime','features','folds','cache_index',
          'eval_list','dev_store','group_map','roster','columns')
SYSTEM = ('checkpoint','ledger_header','ledger_index','projection','authorization','reservation')


class Hold(RuntimeError):
    pass


def need(value, reason):
    if not value:
        raise Hold(reason)


def wire(obj):
    return (json.dumps(obj,sort_keys=True,allow_nan=False,ensure_ascii=False,
                       separators=(',',':'))+'\n').encode('utf8')


def digest(raw):
    return sha256(raw).hexdigest()


def valid_hash(v):
    return type(v) is str and re.fullmatch('[0-9a-f]{64}',v) is not None


@dataclass(frozen=True)
class Root:
    path: str
    device: int
    inode: int

    def checked(self):
        p = Path(self.path)
        s = p.lstat()
        need(p.is_absolute() and p.resolve(strict=True)==p and stat.S_ISDIR(s.st_mode)
             and s.st_ino and (s.st_dev,s.st_ino)==(self.device,self.inode),'private root')
        return p


@dataclass(frozen=True)
class Ticket:
    seed: int
    issue: str
    expected_sha256: str


@dataclass(frozen=True)
class Plan:
    batch: str
    profile: str
    runtime: str
    tickets: tuple
    admin: Root
    private: Root


def _plan(plan, seed):
    need(type(plan) is Plan and type(seed) is int and seed in SEEDS and
         type(plan.batch) is str and plan.batch.strip() and valid_hash(plan.runtime)
         and plan.profile in ('PC_SYNTHETIC','BOUND_DEV'),'plan')
    t = plan.tickets
    need(type(t) is tuple and all(type(x) is Ticket and type(x.seed) is int
         and valid_hash(x.expected_sha256) and type(x.issue) is str and x.issue.strip()
         and x.issue not in {'wf2026100%d_a01'%i for i in (6,7,8)} for x in t)
         and tuple(x.seed for x in t)==SEEDS and len({x.issue for x in t})==3
         and len({x.expected_sha256 for x in t})==3,'tickets')
    a, b = plan.admin.checked(), plan.private.checked()
    need(a!=b and a not in b.parents and b not in a.parents and not a.samefile(b),'storage')
    return t[SEEDS.index(seed)]


def _once(root, name, data):
    base = root.checked()
    flags = os.O_WRONLY | os.O_CREAT | os.O_EXCL | getattr(os,'O_BINARY',0)
    fd = os.open(base/name,flags,0o600)
    with os.fdopen(fd,'wb') as out:
        need(out.write(data)==len(data),'write')
        out.flush()
        os.fsync(out.fileno())
    if os.name=='posix':
        directory = os.open(base,os.O_RDONLY|os.O_DIRECTORY)
        try:
            os.fsync(directory)
        finally:
            os.close(directory)
    root.checked()


def _read(root, name):
    def pin(s):
        need(stat.S_ISREG(s.st_mode) and s.st_nlink==1 and s.st_ino,'private file')
        return s.st_dev,s.st_ino,s.st_size,s.st_mtime_ns
    path = root.checked()/name
    saved = pin(path.lstat())
    with path.open('rb') as stream:
        need(pin(os.fstat(stream.fileno()))==saved,'open identity')
        body = stream.read()
        need(pin(os.fstat(stream.fileno()))==saved,'handle changed')
    need(pin(path.lstat())==saved and len(body)==saved[2],'path changed')
    root.checked()
    return body


def _exact(root, name, raw):
    actual = _read(root,name)
    need(type(raw) is bytes and actual==raw,'readback')
    return actual


def _mark(plan,seed,kind,obj):
    name = str(seed)+'.'+kind
    raw = wire(obj)
    _once(plan.admin,name,raw)
    _exact(plan.admin,name,raw)


def _record(plan,seed,kind):
    raw = _read(plan.admin,str(seed)+'.'+kind)
    row = json.loads(raw)
    need(type(row) is dict and wire(row)==raw,'record')
    return row


def _scope(plan,ticket):
    return dict(plan=digest(wire(asdict(plan))),ticket=asdict(ticket))


def _previous(plan,seed):
    prior = []
    for t in plan.tickets[:SEEDS.index(seed)]:
        row = _record(plan,t.seed,'closed')
        need(row['scope']==_scope(plan,t) and row['accepted'] is True and
             type(row['exit']) is int and row['exit']==0,'predecessor')
        _verify_receipts(plan,t,row['pid'],row)
        need(wire(row)==wire(dict(_record(plan,t.seed,'sealed'),exit=0,accepted=True)),
             'prior reconciliation')
        prior.append(row)
    return prior


def _verify_receipts(plan,t,pid,r):
    scope = _scope(plan,t)
    who = dict(scope=scope,pid=pid)
    for stage in ('consumed','launched'):
        need(wire(_record(plan,t.seed,stage))==wire(who),'process evidence')
    need(wire(_record(plan,t.seed,'exit'))==wire(dict(who,exit=0))
         and _record(plan,t.seed,'slot')==_record(plan,t.seed,'opening')==scope
         and wire(_record(plan,t.seed,'access'))==wire(r['audit']),'journal')
    b = dict(arm=ARM,seed=t.seed,profile=plan.profile,windows=r['audit']['fetches'],
             days=r['days'],common=r['common'],system=r['system'])
    need(digest(wire(b))==t.expected_sha256,'reconstructed ticket')


def _preflight(plan,t,engine,data,rows):
    need(type(data) is bytes and digest(data)==t.expected_sha256,'binding')
    b = json.loads(data)
    need(wire(b)==data and b['arm']==ARM==engine.ARM and b['seed']==t.seed
         and b['profile']==plan.profile and tuple(engine.SEEDS)==SEEDS,'engine')
    c,s = b['common'],b['system']
    need(set(c)==set(COMMON) and set(s)==set(SYSTEM)
         and all(valid_hash(x) for x in (*c.values(),*s.values()))
         and c['program']==PROGRAM and c['runtime']==plan.runtime,'source pins')
    need(type(rows) is tuple and len(rows)==b['windows']>0,'rows')
    keys = tuple(w.key for w in rows)
    key_hash = digest(wire(keys))
    for old in _previous(plan,t.seed):
        need(c==old['common'] and key_hash==old['audit']['keys_sha256'],'cohort')
        need(all(s[f]!=old['system'][f] for f in SYSTEM if f!='projection'),'reused pin')
    return b,keys,key_hash


def run_member(plan,seed,*,engine,binding_bytes,rows,authorize,open_source,audit_source,seal):
    """Only inside a fresh verified child, with restricted streams and failure journal."""
    t = _plan(plan,seed)
    scope = _scope(plan,t)
    need(_record(plan,seed,'slot')==scope,'unreserved')
    pid = os.getpid()
    _mark(plan,seed,'consumed',dict(scope=scope,pid=pid))
    binding,keys,key_hash = _preflight(plan,t,engine,binding_bytes,rows)
    expected = t.expected_sha256

    def permit(stage):
        need(authorize(seed,expected,stage) is True,'inactive')

    class Source:
        def __init__(self):
            self.seed,self.binding_sha256 = seed,expected
            self.cursor,self.index,self.closed = None,0,False
            self.audit = None

        def fetch(self,key):
            need(not self.closed and self.index<len(keys) and keys[self.index]==key,'source order')
            if self.index==0:
                permit('open')
                _mark(plan,seed,'opening',scope)
                self.cursor = open_source(seed,expected)
                need(self.cursor.seed==seed and self.cursor.binding_sha256==expected,'source identity')
            permit('fetch')
            self.index += 1
            return self.cursor.fetch(key)

        def finish(self,n):
            need(not self.closed and self.index==n==len(keys),'coverage')
            self.closed = True
            result = self.cursor.finish(n)
            need(result is True or result is None,'close')
            permit('audit')
            actual = audit_source(seed,expected)
            required = dict(seed=seed,binding_sha256=expected,activations=1,h5_checks=1,
                            fetches=n,unique=n,keys_sha256=key_hash,closed=True)
            need(type(actual) is dict and wire(actual)==wire(required),'source receipt')
            _mark(plan,seed,'access',required)
            self.audit = required

    cursor = Source()
    readback = None

    def put_and_readback(raw):
        nonlocal readback
        need(cursor.audit is not None and readback is None and type(raw) is bytes and raw,'sink')
        permit('put')
        name = str(seed)+'.cg-dev'
        _once(plan.private,name,raw)
        body = _exact(plan.private,name,raw)
        readback = digest(body)
        return body

    permit('fit')
    cohort = engine.Cohort(profile=plan.profile,program=PROGRAM,runtime=plan.runtime)
    result = cohort.fit_one(seed,expected_sha256=expected,binding_bytes=binding_bytes,
                            rows=rows,source=cursor,put_and_readback=put_and_readback)
    need(cursor.audit is not None and valid_hash(readback) and result==dict(
        seed=seed,binding_sha256=expected,output_sha256=readback,windows=len(keys),
        status='FIT_RETURNED',profile=plan.profile),'fit receipt')
    receipt = dict(scope=scope,pid=pid,days=binding['days'],common=binding['common'],system=binding['system'],
                   audit=cursor.audit,output_sha256=readback)
    permit('seal')
    need(seal(json.loads(wire(receipt))) is True,'seal')
    _mark(plan,seed,'sealed',receipt)


def worker_exit(*args,**kwargs):
    """Entry for a private launcher. No exception details through child stderr."""
    try:
        run_member(*args,**kwargs)
    except BaseException:
        raise SystemExit(1) from None


def supervise(plan,seed,*,authorize,launch,confirm_seal,reconcile):
    """Trusted parent only. All failures and intermediate records remain private."""
    t = _plan(plan,seed)
    scope = _scope(plan,t)
    _previous(plan,seed)
    need(authorize(seed,t.expected_sha256,'reserve') is True,'inactive')
    _mark(plan,seed,'slot',scope)
    child = launch(seed)
    need(isinstance(child,BaseProcess) and type(child.pid) is int,'launch')
    pid = child.pid
    _mark(plan,seed,'launched',dict(scope=scope,pid=pid))
    child.join()
    rc = child.exitcode
    need(type(rc) is int,'unknown exit')
    _mark(plan,seed,'exit',dict(scope=scope,pid=pid,exit=rc))
    need(rc==0,'child exit')
    r = _record(plan,seed,'sealed')
    _verify_receipts(plan,t,pid,r)
    need(r['scope']==scope and r['pid']==pid and valid_hash(r['output_sha256'])
         and r['audit']==_record(plan,seed,'access') and r['audit']['seed']==seed
         and r['audit']['binding_sha256']==t.expected_sha256,'private receipt')
    n = r['audit']['fetches']
    need(type(n) is int and n>0 and (plan.profile=='PC_SYNTHETIC' or n==2915)
         and wire(r['audit'])==wire(dict(seed=seed,binding_sha256=t.expected_sha256,
            activations=1,h5_checks=1,fetches=n,unique=n,keys_sha256=r['audit']['keys_sha256'],
            closed=True)) and valid_hash(r['audit']['keys_sha256']),'account')
    need(authorize(seed,t.expected_sha256,'close') is True,'inactive')
    r.update(exit=rc)
    need(confirm_seal(json.loads(wire(r))) is True,'seal evidence')
    need(reconcile(json.loads(wire(r))) is True,'reconciliation')
    need(authorize(seed,t.expected_sha256,'commit') is True,'inactive')
    r.update(accepted=True)
    _mark(plan,seed,'closed',r)
    return dict(seed=seed,status='ACCOUNTED')
