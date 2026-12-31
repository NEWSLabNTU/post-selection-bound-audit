"""Trusted custodian interface for the common read stage. Not a launcher.
Only after link_n.load in a fresh worker. No default permit or filesystem fallback.
No caller-selected paths. Only the parent constrains the process and its children.
"""
from pathlib import Path
import os
import sys
import time
import budget_joint
import threading
from types import SimpleNamespace

HERE=Path(__file__).resolve().parent
def check(condition,stage):
    if not condition:
        raise ValueError(stage)

import anchor_n as a
import project_joint as core

def view_digest(v):
    return a.ident([v.cell,v.name,v.columns,v.axis,v.pins])

def validate_view(v,constants,release):
    m=core.m
    check(type(v) is m.world.link.View and (v.cell,v.name,v.columns)==(m.MODEL,m.VIEW,m.COLUMNS)
          and type(v.axis) is tuple and type(v.pins) is tuple and
          len(set(v.axis))==len(v.axis)==len(set(v.pins))==len(v.pins)==constants.NWIN
          and all(type(s) is str and s for s in v.axis) and all(a.pin(h) for h in v.pins)
          and view_digest(v)==release['view'],'expected-view')

def contract():
    # Mirrors deep_dt_b_02, CL1318 and the B4 independent reader in the approved code tree.
    return SimpleNamespace(SEEDS=a.SEEDS,SHARED=dict(a.SHARED),FIXED=dict(a.FIXED),TAG=a.TAG,
        WEIGHTS=dict(a.WEIGHTS),B1_ATTEMPT=dict(a.B1_ATTEMPT),INDEX=a.INDEX,ACT=a.ACT,
        CLOSE_IDENT=a.CLOSE_IDENT,N=a.N,ROWB=a.ROWB,NWIN=a.NWIN,SUPERSET=5867,LIVE=3247,
        REFERENCE='ec58a42e842a779864bcb555623e467d5ec3ad5befd86d060495182b99f5e277')

def _site():
    import pwd,socket,resource
    check(sys.platform=='linux' and sys.flags.isolated and sys.dont_write_bytecode and __debug__
          and os.getuid()==os.geteuid()==1000090 and pwd.getpwuid(os.getuid()).pw_name=='thsxw'
          and socket.gethostname()=='newslab-server-241' and resource.getrlimit(resource.RLIMIT_CORE)[0]==0,
          'site')

def _fetch(role,sizes,stamp):
    p=a.FIXED[role]
    check(a.metadata(role)==stamp,'before-open')
    # Walk fixed absolute parents without following links, even during a directory swap.
    flags=os.O_RDONLY|os.O_DIRECTORY|os.O_NOFOLLOW
    parent=os.open(p.anchor,flags)
    try:
        for part in p.parts[1:-1]:
            child=os.open(part,flags,dir_fd=parent)
            os.close(parent)
            parent=child
        fd=os.open(p.name,os.O_RDONLY|os.O_NONBLOCK|os.O_NOFOLLOW,dir_fd=parent)
    finally:
        os.close(parent)
    with os.fdopen(fd,'rb') as f:
        check(a.state(os.fstat(fd))==stamp,'opened-identity')
        spans=sizes or (stamp[5],)
        check(sum(spans)==stamp[5] and all(type(x) is int and x>0 for x in spans),'member-length')
        chunks=tuple(f.read(n) for n in spans)
        check(tuple(map(len,chunks))==spans and f.read(1)==b'','changed-size')
        check(a.state(os.fstat(fd))==stamp==a.metadata(role),'after-read')
    return chunks

def _drive(keeper,constants,closed,document,pin,identity,fetch,expected_view):
    check(type(document) is bytes and a.pin(pin) and a.sha(document)==pin,'scope-bytes')
    release=a.strict(document)
    validate_view(expected_view,constants,release)
    expected,_=core.scope(closed,constants,release)
    # No file is opened to discover suitability. All twelve roles are independently selected
    # and verified by the owner BEFORE their filesystem metadata is consulted.
    check(keeper.confirm(pin,tuple((k,v,release['members'][k]['proof']) for k,v in expected.items())) is True,'independent-proof')
    stamps={k:identity(k) for k in expected}
    check(len(set((s[0],s[1]) for s in stamps.values()))==len(expected),'aliased-file')
    sizes={k:stamps[k][5] for k in expected}
    budget=keeper.room(pin,tuple(sizes.items()))
    check(budget_joint.usable(budget,constants,sizes,time.time_ns(),pin) is True,'budget')
    check(keeper.locked(budget['generation'],pin) is True,'allocation')
    seen=[]
    def read_member(role,sizes):
        check(role==tuple(expected)[len(seen)] and keeper.current(pin) is True,'current')
        chunks=fetch(role,sizes,stamps[role])
        seen.append((role,stamps[role]))
        return chunks
    projected=core.assemble(closed,constants,release,read_member,expected_view)
    check(tuple(k for k,_ in seen)==tuple(expected) and keeper.current(pin) is True,'read-set')
    # Independently compare actual opens including descendants and counters, not merely this list.
    check(keeper.reconcile(pin,tuple(seen)) is True,'open-audit')
    return projected

def _once(op):
    lock=threading.Lock()
    def read():
        check(lock.acquire(blocking=False),'consumed')
        # Intentionally never release: success, exception and reentry all consume this handle.
        return op()
    return read

def bind(keeper,expected_view):
    """Called in the CPU worker by its original custodian, after separate live review.
    keeper.admit validates the externally authenticated scope, enforces the allowlist,
    starts file-open observation, and returns (original B4 close bytes, scope bytes,
    externally bound scope sha256). It may not infer evidence from the products.
    The outer custodian is responsible for auditing failures and genuine final exit.
    """
    def take():
        _site()
        close,document,pin=keeper.admit(a.TAG,a.CLOSE_IDENT,tuple(a.FIXED))
        try:
            check(type(close) is bytes,'original-close')
            closed=a.close_record(close)
            return _drive(keeper,contract(),closed,document,pin,a.metadata,_fetch,expected_view)
        except BaseException:
            keeper.failed()
            raise
    return _once(take)
