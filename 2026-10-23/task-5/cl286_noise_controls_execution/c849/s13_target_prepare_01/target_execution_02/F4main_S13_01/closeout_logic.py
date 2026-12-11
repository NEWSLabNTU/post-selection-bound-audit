"""Bounded S12 transport and owned-child closeout; no candidate imports."""
import json
from multiprocessing.reduction import ForkingPickler

def error(stage, exc):
    return dict(stage=stage,type=type(exc).__name__,message=str(exc))

def receive_terminal(conn):
    # Called only after the owned sender has exited and parent's sender is closed.
    try:
        raw=conn.recv_bytes()
    except (EOFError,BrokenPipeError) as exc:
        if isinstance(exc,BrokenPipeError) and getattr(exc,'winerror',None) not in (None,109,232):
            raise
        return dict(kind='empty',payload=None,terminal_error=error('closed_pipe',exc))
    value=ForkingPickler.loads(raw)  # decoding EOF is malformed, never transport EOF
    if not isinstance(value,tuple) or len(value)!=2 or not isinstance(value[0],dict) or value[1] is not None:
        raise ValueError('malformed native receipt tuple')
    return dict(kind='receipt',payload=value[0])

def close_owned(p,conn,write,metadata,primary=None,writer_closed=True):
    """Always attempt cleanup before decoding/writing; errors remain ordered and fatal."""
    errors=[] if primary is None else [primary]
    timed_out=False
    try:
        p.join(10)
        timed_out=p.is_alive()
    except BaseException as exc:
        errors.append(error('initial_join',exc))
    finally:
        for action in ('terminate','kill'):
            try:
                if p.is_alive():
                    getattr(p,action)();p.join(5)
            except BaseException as exc:
                errors.append(error(action,exc))
    alive=True
    identity_known=False
    try:
        alive=p.is_alive()
        state=dict(metadata,child_pid=p.pid,child_exit=p.exitcode,child_alive=alive,timed_out=timed_out)
        identity_known=state['child_pid'] is not None and state['child_exit'] is not None
    except BaseException as exc:
        errors.append(error('ownership_read',exc));state=dict(metadata,child_alive=True,timed_out=timed_out)
    transport=None
    if alive or not identity_known or not writer_closed:
        errors.append(dict(stage='ownership',type='UnresolvedChild',message='owned child/sender terminal identity unresolved'))
    else:
        try:transport=receive_terminal(conn)
        except BaseException as exc:errors.append(error('receipt',exc))
    try:conn.close()
    except BaseException as exc:errors.append(error('pipe_close',exc))
    # A failure in any evidence write cannot skip subsequent ownership/closeout writes.
    for name,value in [('ownership.json',state),('transport.json',transport)]+(
            [('returned_receipt.json',transport['payload'])] if transport and transport['kind']=='receipt' else []):
        try:write(name,value)
        except BaseException as exc:errors.append(error('write:'+name,exc))
    result=dict(ownership=state,transport=transport,errors=errors,ok=not errors)
    try:write('closeout.json',result)
    except BaseException as exc:
        errors.append(error('write:closeout.json',exc));result['ok']=False
    print('S12_CLOSEOUT '+json.dumps(result),flush=True)
    return result

def require_outcome(mode,closed,witness_present,stage):
    """Receipt absence is transport information, never a success criterion alone."""
    if not closed['ok'] or closed['errors']:raise ValueError('closeout errors')
    owned=closed['ownership'];t=closed['transport']
    if owned['child_alive'] or owned['child_pid'] is None or owned['child_exit'] is None:
        raise ValueError('unresolved owned child')
    if mode=='positive':
        if owned['child_exit']!=0 or owned['timed_out'] or not witness_present or t['kind']!='empty':
            raise ValueError('positive ownership/witness/transport')
    elif mode=='stalled_child':
        if not owned['timed_out'] or owned['child_exit']==0 or witness_present or stage!='stalled_child' or t['kind']!='empty':
            raise ValueError('stall stage/ownership/transport')
    else:
        expected={'forbidden_access':'PermissionError: S11 forbidden filesystem operation: open',
                  'helper_failure':'RuntimeError: S11 planned helper failure after authentication',
                  'publication':'RuntimeError: S11 planned publication faults completed'}[mode]
        if owned['timed_out'] or owned['child_exit']!=40 or witness_present or stage!=mode or t['kind']!='receipt':
            raise ValueError('negative stage/ownership/transport')
        r=t['payload']
        if any(k not in r or type(r[k]) is not type(v) or r[k]!=v for k,v in dict(role='A1',seed='20261006',epsilon=None,status='stopped',opens=0,closes=0,gets=0,error=expected).items()):
            raise ValueError('missing or wrong-cause native receipt')
    return True
