"""Focused primitives for actual S12 functions; never imports a candidate."""
import copy,json,multiprocessing as mp
from pathlib import Path
from closeout_logic import close_owned,receive_terminal,require_outcome
HERE=Path(__file__).resolve().parent
rows=[]
def eq(name,got,want):
    row=dict(check=name,observed=got,expected=want,match=got==want);rows.append(row);print(json.dumps(row),flush=True)
    if got!=want:raise AssertionError(name)
def refusal(name,fn,expected):
    try:fn()
    except Exception as exc:eq(name,type(exc).__name__+': '+str(exc),expected)
    else:eq(name,'accepted',expected)
def pipe(value=None,raw=None):
    r,s=mp.Pipe(False)
    if raw is not None:s.send_bytes(raw)
    elif value is not None:s.send(value)
    s.close();return r
class Owned:
    pid=123
    def __init__(self,alive=False,stuck=False,join_fault=False):
        self.alive=alive;self.exitcode=None if alive else 0;self.stuck=stuck;self.join_fault=join_fault;self.actions=[]
    def join(self,n):
        self.actions.append(['join',n])
        if self.join_fault:self.join_fault=False;raise RuntimeError('primary join fault')
    def is_alive(self):return self.alive
    def terminate(self):
        self.actions.append(['terminate'])
        if not self.stuck:self.alive=False;self.exitcode=1
    def kill(self):
        self.actions.append(['kill'])
        if not self.stuck:self.alive=False;self.exitcode=1
def close(p,conn,fail_write=False):
    saved={}
    def write(n,d):
        if fail_write and n=='ownership.json':raise OSError('secondary evidence fault')
        saved[n]=copy.deepcopy(d)
    return close_owned(p,conn,write,dict(parent_pid=12)),saved
def run():
    r=pipe();empty=receive_terminal(r);r.close();eq('real closed empty pipe',empty['kind'],'empty')
    c,s=close(Owned(),pipe());eq('empty transport cleanup',c['ok'],True)
    eq('positive empty with witness',require_outcome('positive',c,True,'positive'),True)
    refusal('empty does not invent witness',lambda:require_outcome('positive',c,False,'positive'),'ValueError: positive ownership/witness/transport')
    bad=copy.deepcopy(c);bad['ownership']['child_exit']=40
    refusal('empty does not excuse child failure',lambda:require_outcome('positive',bad,True,'positive'),'ValueError: positive ownership/witness/transport')
    for mode,reason in [('helper_failure','RuntimeError: S11 planned helper failure after authentication'),('forbidden_access','PermissionError: S11 forbidden filesystem operation: open'),('publication','RuntimeError: S11 planned publication faults completed')]:
        receipt=dict(role='A1',seed='20261006',epsilon=None,status='stopped',opens=0,closes=0,gets=0,error=reason)
        p=Owned();p.exitcode=40
        good,saved=close(p,pipe((receipt,None)))
        eq(mode+' valid reason',require_outcome(mode,good,False,mode),True)
        wrong=copy.deepcopy(good);wrong['transport']['payload']['error']='unrelated'
        refusal(mode+' wrong cause',lambda:require_outcome(mode,wrong,False,mode),'ValueError: missing or wrong-cause native receipt')
        missing=copy.deepcopy(good);missing['transport']=dict(kind='empty',payload=None)
        refusal(mode+' missing receipt',lambda:require_outcome(mode,missing,False,mode),'ValueError: negative stage/ownership/transport')
        absent=copy.deepcopy(good);del absent['transport']['payload']['error']
        refusal(mode+' absent error',lambda:require_outcome(mode,absent,False,mode),'ValueError: missing or wrong-cause native receipt')
        absent=copy.deepcopy(good);del absent['transport']['payload']['epsilon']
        refusal(mode+' absent epsilon',lambda:require_outcome(mode,absent,False,mode),'ValueError: missing or wrong-cause native receipt')
        wrong=copy.deepcopy(good);wrong['transport']['payload']['opens']=False
        refusal(mode+' bool not count',lambda:require_outcome(mode,wrong,False,mode),'ValueError: missing or wrong-cause native receipt')
    for name,value,raw in [('wrong shape',{'error':'x'},None),('truncated pickle',None,b'')]:
        broken,saved=close(Owned(),pipe(value,raw))
        eq(name+' fatal',broken['ok'],False)
        eq(name+' classified receipt',broken['errors'][0]['stage'],'receipt')
        eq(name+' ownership retained','ownership.json' in saved,True)
    p=Owned(alive=True);stalled,saved=close(p,pipe())
    eq('stall prescribed disposition',require_outcome('stalled_child',stalled,False,'stalled_child'),True)
    refusal('stall missing stage',lambda:require_outcome('stalled_child',stalled,False,'other'),'ValueError: stall stage/ownership/transport')
    p=Owned(alive=True,join_fault=True);failed,saved=close(p,pipe(),True)
    eq('primary retained',failed['errors'][0]['message'],'primary join fault')
    eq('secondary retained',failed['errors'][1]['message'],'secondary evidence fault')
    eq('cleanup after primary',p.alive,False)
    eq('cleanup after primary called terminate',['terminate'] in p.actions,True)
    eq('failure not success',failed['ok'],False)
    eq('other evidence survives write failure','closeout.json' in saved,True)
    p=Owned(alive=True,stuck=True);unresolved,saved=close(p,pipe())
    eq('unresolved fatal',unresolved['ok'],False)
    eq('unresolved no receive',unresolved['transport'],None)
    eq('kill attempted',['kill'] in p.actions,True)
    eq('finite cleanup bounds',p.actions,[['join',10],['terminate'],['join',5],['kill'],['join',5]])
    class NoRead:
        def recv_bytes(self):raise AssertionError('must not read unresolved sender')
        def close(self):pass
    result=close_owned(Owned(),NoRead(),lambda n,d:None,{},writer_closed=False)
    eq('open sender blocks receive',result['transport'],None)
    eq('open sender refuses',result['ok'],False)
    p=Owned();p.exitcode=None
    result=close_owned(p,NoRead(),lambda n,d:None,{})
    eq('unknown exit blocks receive',result['transport'],None)
    eq('unknown exit refuses',result['ok'],False)
completed=False
first_error=None
try:
    run();completed=True
except BaseException as exc:
    first_error=dict(type=type(exc).__name__,error=str(exc));raise
finally:
    with (HERE/'records/PREFLIGHT_r2.json').open('x',encoding='utf8') as f:json.dump(dict(passed=completed and bool(rows) and all(x['match'] for x in rows),completed=completed,first_error=first_error,checks=rows),f,indent=2)
