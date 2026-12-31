"""Deployment functions for the approved Linux launcher. No CLI, grants or discovery."""
import os
import signal
import socket
import struct
import sys
import threading
import time
from contextlib import ExitStack, contextmanager
import bounded_q
import local29p as old

s = old.s
need = s.need


def _linux():
    need(sys.platform == 'linux' and sys.flags.isolated and sys.flags.dont_write_bytecode
         and not sys.flags.optimize, 'deployment runtime')


@contextmanager
def _deadline(seconds):
    # Only for the dedicated single main thread in the source or receiving process.
    _linux()
    seconds = bounded_q.seconds(seconds)
    need(threading.current_thread() is threading.main_thread() and threading.active_count()==1
         and signal.getsignal(signal.SIGALRM)==signal.SIG_DFL
         and signal.getitimer(signal.ITIMER_REAL)==(0.0,0.0)
         and signal.SIGALRM not in signal.pthread_sigmask(signal.SIG_BLOCK, [])
         and signal.SIGALRM not in signal.sigpending(), 'alarm not reserved')
    stop = time.monotonic()+seconds
    expired = False

    def timeout(*unused):
        nonlocal expired
        expired = True
        raise TimeoutError('handoff deadline')

    previous = signal.signal(signal.SIGALRM, timeout)
    try:
        signal.setitimer(signal.ITIMER_REAL, seconds)
        yield
        if expired or time.monotonic() >= stop:
            raise TimeoutError('late handoff')
    finally:
        signal.setitimer(signal.ITIMER_REAL, 0)
        signal.signal(signal.SIGALRM, previous)


def _peer(channel, pid, ids):
    need(type(ids) is tuple and len(ids)==2 and
         all(type(v) is int and v>=0 for v in ids), 'credential pin')
    with socket.fromfd(channel.conn.fileno(), socket.AF_UNIX, socket.SOCK_STREAM) as sock:
        raw=sock.getsockopt(socket.SOL_SOCKET, socket.SO_PEERCRED, struct.calcsize('3i'))
        need(struct.unpack('3i',raw)==(pid,*ids), 'endpoint credential')


def _target(plan, seed, pid, binding_bytes):
    from transfer_o import target
    return target(plan, seed, pid, binding_bytes)


@contextmanager
def source_listener(*, plan, seed, pid, binding_bytes, entry, summary, token, key,
                    root, child_ids, seconds):
    """Enter before publishing readiness through existing independent custody."""
    _linux()
    address = _target(plan,seed,pid,binding_bytes)
    sender = old.Transfer(address=address, entry=entry, summary=summary, source_pid=os.getpid(),
                          token=token, key=key, root=root)
    try:
        with _deadline(seconds):
            sender.listen()
            yield lambda batch: _deliver(batch,sender,child_ids)
            need(sender.frames==14 and sender.conn is not None and sender.conn.closed,
                 'source incomplete')
    finally:
        sender.close()


def _deliver(batch, sender, child_ids):
    from source_batch import Batch
    _linux()
    need(type(batch) is Batch and type(sender) is old.Transfer and sender.conn is None
         and not sender.frames, 'source ownership')
    sender.accept()
    _peer(sender, sender.child, child_ids)
    import json
    seed = json.loads(sender.addr)['seed']
    need(batch.deliver(seed,sender.child,sender) is True, 'handoff')


class _Receiver(old.Transfer):
    def received(self, address, summary):
        result = super().received(address, summary)
        self._budget.close()
        return result


def worker(plan,seed,*,binding_bytes,receive_seconds,private_handoff,**worker_fields):
    """Inside original isolated loader only. Obtain per-member pins after one_transfer."""
    import junction_o
    _linux()
    with ExitStack() as budget:
        def endpoint(address,entry):
            need(address==_target(plan,seed,os.getpid(),binding_bytes),'child target')
            budget.enter_context(_deadline(receive_seconds))
            # Independent original service verifies the active PID, reservation and ready event.
            pins=private_handoff(address,entry)
            need(type(pins) is dict and set(pins)=={'address','entry','summary','source_pid',
                 'token','key','root','source_ids','attestor'} and pins['address']==address
                 and pins['entry']==entry,'handoff scope')
            rx=_Receiver(**{k:pins[k] for k in ('address','entry','summary','source_pid',
                                                 'token','key','root')})
            rx._budget=budget
            budget.callback(rx.close)
            pair=rx.endpoint(address,entry,attestor=pins['attestor'])
            _peer(rx,rx.source,pins['source_ids'])
            return pair
        return junction_o.worker(plan,seed,binding_bytes=binding_bytes,endpoint=endpoint,
                                 **worker_fields)


def supervise(plan, seed, *, boot, watch, lifetime, grace, **supervisor_fields):
    """boot is the approved importable isolated loader, passed only the active seed."""
    import junction_o
    _linux()
    member = None

    def launch(active):
        nonlocal member
        need(member is None and type(active) is int and active==seed, 'one launch')
        row=s._record(plan,active,'custody2-reservation')
        need(row['scope']==s._scope(plan,plan.tickets[s.SEEDS.index(active)]),'reservation')
        member=bounded_q.Member(target=boot,args=(active,))
        return member.begin(root=watch,seed=active,entry=row['value']['entry'],
                            lifetime=lifetime,grace=grace)
    try:
        return junction_o.supervise(plan,seed,launch=launch,**supervisor_fields)
    finally:
        if member is not None:
            member.finish()


def withdraw(plan,seed,*,request,independent,entry,vault):
    """Inside authenticated vault.withdraw_first, after writer exclusion and handle closure.
    Returns a local marker digest only. The protected service must verify actual withdrawal.
    """
    _linux()
    ticket=s._plan(plan,seed)
    need(plan.profile=='BOUND_DEV' and type(request) is dict and
         set(request)=={'entry','identity','receipt'} and request['entry']==entry
         and s.wire(request)==s.wire(independent)
         and request['receipt']['scope']==s._scope(plan,ticket)
         and 'exit' not in request['receipt'], 'first evidence')
    return old.withdraw_first(plan.private,vault,seed,request['identity'],entry)


def match_bytes(scope, request, control, observer, observed, first, confirmation):
    """Compare independently reconstructed accounts. No role may derive its response here."""
    need(type(request) is dict and set(request)=={'match','receipt'}, 'archive request')
    receipt=request['receipt']
    need(type(receipt) is dict and set(receipt)=={'scope','pid','days','common','system',
         'audit','output_sha256','exit'} and s.wire(receipt['scope'])==s.wire(scope)
         and type(receipt['pid']) is int and receipt['pid']>0 and type(receipt['exit']) is int
         and receipt['exit']==0 and s.valid_hash(receipt['output_sha256']), 'exit receipt')
    body=s.wire(receipt)
    events={}
    for role,record in (('control',control),('observer',observer)):
        event=record['event']
        need(s.valid_hash(event) and event!='0'*64 and
             s.wire(record)==s.wire(dict(event=event,receipt=receipt,complete=True)), 'account')
        events[role]=event
    need(events['control']!=events['observer'] and s.valid_hash(confirmation)
         and confirmation!='0'*64 and s.wire(request['match'])==s.wire(
             dict(events=events,confirmation=confirmation,receipt=s.digest(body))), 'match')
    before=receipt.copy()
    del before['exit']
    need(s.valid_hash(first['entry']) and first['entry']!='0'*64
         and s.valid_hash(first['object']) and s.valid_hash(first['lock'])
         and first['receipt']==s.digest(s.wire(before)) and s.wire(observed)==s.wire(
             dict(pid=receipt['pid'],entry=first['entry'],exit=0)), 'first and exit')
    return body


def archive(plan,seed,*,archive_root,request,control,observer,observed,first,confirmation):
    """Inside authenticated vault.archive_once, after original check_withdrawal."""
    _linux()
    ticket=s._plan(plan,seed)
    need(plan.profile=='BOUND_DEV','archive scope')
    body=match_bytes(s._scope(plan,ticket),request,control,observer,observed,first,confirmation)
    import json
    return old.archive_once(archive_root,seed,json.loads(body),s.digest(body))
