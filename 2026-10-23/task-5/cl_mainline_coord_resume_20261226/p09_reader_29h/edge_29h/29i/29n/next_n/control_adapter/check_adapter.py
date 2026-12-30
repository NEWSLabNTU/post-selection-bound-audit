"""New reader-only file tests, no previous scenarios or attachment."""
from dataclasses import asdict, replace
from hashlib import sha256
import json
import os
from pathlib import Path
import sys

HERE = Path(__file__).resolve().parent
I, T5 = HERE.parents[2], HERE.parents[6]
OUT = HERE/'records'
WF = T5/'cl1331_wf_nuplan_142'
REG = T5/'cl_mainline_coord_resume_20261226/takeover/reg29i'
sys.path[:0] = list(map(str,[HERE,HERE.parent,I/'29n/ready_n',I/'29n',I/'29n2',
                            I/'29j',I/'critical',I/'claim',I/'next_r2',I.parent,
                            REG,WF/'primary_29a',WF/'evidence_link_pc_1228']))
import control_adapter as ca
import direct_n
import file29
import service_link as link


def check(name, observed, expected):
    print(name,'observed',observed,'expected',expected,flush=True)
    if observed != expected:
        raise AssertionError(name)


def reject(name, fn, reason):
    try:
        fn()
    except file29.Stop as error:
        check(name,str(error),reason)
        return
    raise AssertionError(name)


def make(name):
    p = OUT/name
    p.mkdir()
    stat = p.stat()
    return ca.Store(p,stat.st_dev,stat.st_ino)


def new(root, name, data):
    p = root.directory/name
    file29.once(p,data)
    return ca.Location(root,p)


def encode(obj):
    return json.dumps(obj, default=str, sort_keys=True, separators=(',',':')).encode('utf8')


control_dir, reg_dir, live_dir, lock_dir, admin, objects = map(
    make, ('owner','engineering','current','mutex','private','objects'))
anchor = new(lock_dir,'artificial',b'X')
info = anchor.path.stat()
pin = ca.LockFile('toy',lock_dir,anchor.path,info.st_dev,info.st_ino)
binding = link.Binding(link.DOMAIN,'fiction',7,'pack','keys','day',
                       tuple((s,'index') for s in link.SYSTEMS),(('unit','version'),),
                       tuple((e,'fake') for e in link.EXTERNAL),'fiction-w','fiction-r')
a = ca.Activation('fiction-7',binding,objects.directory,objects.device,objects.inode,100,200)
issue = ca.Issue(a,pin,'only-7',ca.Process(os.getpid()+1,'fake-w'),ca.Process(os.getpid(),'fake-r'))
row = ca.Registration(issue,admin,'epoch-7','primary',True,False)
snapshot = ca.Snapshot(a,'primary',True,False)
# Independent literal and synthetic bytes. No field is taken from an actual approval.
approved = ca.Approved(sha256(b'FICTION-7 primary').hexdigest(),a,('primary',))
control = new(control_dir,'immutable',b'FICTION-7 primary')
entry = dict(approval_sha256=approved.sha256,registration=asdict(row))
ledger = new(reg_dir,'one',encode([entry]))
live = dict(approval_sha256=approved.sha256,snapshot=asdict(snapshot))
status = new(live_dir,'state',encode(live))
now = 100
args = dict(approved=approved,coordinator='fixture',principal='fiction-r',control=control,
            ledger=ledger,status=status,clock=lambda:now)
seen = []


def trace(frame,event,result):
    if event=='return' and frame.f_code is file29.stable.__code__ and type(result) is bytes:
        seen.append(frame.f_locals['path'].relative_to(OUT).as_posix())


def connect(**delta):
    ports = ca.sources(**dict(args,**delta))
    return direct_n.inject(pin=pin,**ports)


def sample(issuer):
    with direct_n.base._locked(pin):
        return issuer('fiction-7')


with direct_n.base._locked(pin):
    read = connect()
sys.setprofile(trace)
try:
    check('same projected row',sample(read)==(row,),True)
    check('first independent reads',seen,['owner/immutable','engineering/one','current/state'])
    seen.clear()
    now = 200
    reject('expired',lambda:sample(read),'inactive')
    check('independent expiry reads',seen,['owner/immutable','engineering/one','current/state'])
    now = 150
    seen.clear()
    # Preserve the initial byte version. Change only the revoked flag of
    # this unpublished test fixture, under the same mutex and same path.
    with direct_n.base._locked(pin):
        new(live_dir,'initial-copy',encode(live))
        withdrawn = encode(dict(live,snapshot=asdict(replace(snapshot,revoked=True))))
        with status.path.open('wb') as f:
            f.write(withdrawn)
    reject('new withdrawal',lambda:sample(read),'no live permission')
    check('independent withdrawal reads',seen,['owner/immutable','engineering/one','current/state'])
    seen.clear()
    with direct_n.base._locked(pin):
        valid = new(live_dir,'valid',encode(live))
        wrong = new(control_dir,'same-ref-other-body',b'FICTION-7 primary!')
        dup = new(reg_dir,'duplicate',encode([entry,entry]))
        shifted = dict(entry,registration=asdict(replace(row,issue=replace(issue,
                  activation=replace(a,binding=replace(binding,package='different'))))))
        wrong_scope = new(reg_dir,'same-ref-other-package',encode([shifted]))
        wrong_live = new(live_dir,'same-ref-other-keys',encode(dict(live,snapshot=asdict(
            replace(snapshot,activation=replace(a,binding=replace(binding,keys='different')))))))
        other_use = new(reg_dir,'outside',encode([dict(entry,registration=asdict(
            replace(row,purpose='prior')))]))
        reject('shared path',lambda:connect(status=ledger),'shared control file')
        bad = connect(control=wrong,status=valid)
        twice = connect(ledger=dup,status=valid)
        drift = connect(ledger=wrong_scope,status=valid)
        change = connect(status=wrong_live)
        extra = connect(ledger=other_use,status=valid)
    reject('same reference other bytes',lambda:sample(bad),'control bytes')
    check('no source consulted on wrong body',seen,['owner/same-ref-other-body'])
    reject('duplicate registration',lambda:sample(twice),'registration count')
    reject('other package',lambda:sample(drift),'unapproved activation')
    reject('other ordered keys',lambda:sample(change),'clearance activation')
    reject('use outside approval',lambda:sample(extra),'unapproved use')
finally:
    sys.setprofile(None)
print('RESULT: PASS')
