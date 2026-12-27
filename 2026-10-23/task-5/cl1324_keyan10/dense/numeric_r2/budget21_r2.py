"""Proposed E9-only adapter for existing 241 custody. No key, grant, or command.
All runtime and decision material is supplied by the authenticated original operator.
No group values enter the budget policy. A missing authorization never means continue.
"""
from hashlib import sha256
from pathlib import Path
import json, math, os, time

SERIES='3414480367a108bb27e4ff2c5111b0ac9a81e6e6c9fd1a5dde1409acb3334bdd'
GRID='55a7608372c08aaafd3dfcb8ab2c4556d967dab8472f8a1381c1bdca521b1952'
LIMIT=48*3600
TAIL=2*3600

def need(v):
    if not v: raise RuntimeError('HOLD E9 budget')

def ident(x):
    return sha256(json.dumps(x,sort_keys=True,separators=(',',':'),allow_nan=False).encode()).hexdigest()

def pin(x):
    need(type(x) is str and len(x)==64 and all(i in '0123456789abcdef' for i in x) and int(x,16)>0)
    return x

def quote(t):
    need(type(t) in (float,int) and math.isfinite(t) and t>0)
    return math.ceil(t*267/2)+TAIL  # t + 106 * 1.25t + two hours

class Budget:
    scope='E9'
    def __init__(self,series,original,cfg,reader,decision,verify_owner,journal,check_room):
        need(sha256(Path(series.__file__).read_bytes()).hexdigest()==SERIES and series.PLAN==GRID)
        self.groups=tuple(series.groups())
        need(len(self.groups)==107 and self.groups[0]==(1,'P0',0,0))
        need(original.scope==cfg['scope']==reader['scope']==self.scope and cfg['model']=='DenseTNT')
        self.pid=os.getpid()
        self.cfg=pin(reader['configuration'])
        self.original=original
        self.verify_owner=verify_owner
        self.journal=journal
        self.check_room=check_room
        self.i=0
        self.state='first'
        self.started=time.monotonic()
        self.decision=dict(decision)
        d=self.decision
        self.tag=ident(d)
        need(set(d)=={'series','grid','scope','model','configuration','reader','attempt','rule','mode',
                      'limit_s','overhead_s','rest','expires_ns','authority','adapter'})
        need(d['adapter']==sha256(Path(__file__).read_bytes()).hexdigest())
        need(d['scope']=='E9' and d['model']=='DenseTNT' and d['configuration']==self.cfg)
        need(d['series']==SERIES and d['grid']==GRID and d['rest']==ident(self.groups[1:]))
        need(d['rule']=='t+106*1.25*t+7200' and d['limit_s']==LIMIT and d['overhead_s']==TAIL)
        need(d['mode'] in ('timing_only','preapproved_conditional_106'))
        need(d['reader']==sha256(json.dumps(reader,ensure_ascii=False,sort_keys=True,allow_nan=False).encode()).hexdigest() and type(d['expires_ns']) is int)
        need(type(d['attempt']) is str and d['attempt']==reader['attempt'] and d['attempt'] and pin(d['authority']))
        self.checked()
        need(self.check_room(self.cfg,self.pid,0) is True)
        for name in ('released','verify','reserve','accept','verify_e9_modules_and_oracle','seed_receipt'):
            fn=getattr(original,name)
            need(callable(fn))
            setattr(self,name,fn)

    def checked(self):
        need(os.getpid()==self.pid and ident(self.decision)==self.tag)
        need(self.verify_owner(self.tag,self.cfg,self.pid) is True)
        need(time.time_ns()<self.decision['expires_ns'] and time.monotonic()-self.started<LIMIT)

    def restricted_group_receipt(self,cfg,key,result):
        need(cfg==self.cfg and self.i<len(self.groups) and key==self.groups[self.i])
        need(self.state==('first' if self.i==0 else 'run'))
        need(self.original.restricted_group_receipt(cfg,key,result) is True)
        self.i+=1
        self.checked()
        if 1<self.i<107:
            need(self.check_room(self.cfg,self.pid,107-self.i) is True)
            need(self.fits(self.charged*(107-self.i)+TAIL))
        return True

    def fits(self,remaining):
        return (time.monotonic()-self.started+remaining<=LIMIT and
                time.time_ns()+math.ceil(remaining*1e9)<self.decision['expires_ns'])

    def confirm_signed_budget(self,cfg,elapsed,plan):
        need(self.i==1 and self.state=='first' and (cfg,plan)==(self.cfg,GRID))
        self.state='deciding'
        self.checked()
        total=quote(elapsed)
        self.charged=elapsed*1.25
        need(elapsed<=time.monotonic()-self.started)
        allowed=(self.decision['mode']=='preapproved_conditional_106' and total<=LIMIT and
                 self.fits(106*self.charged+TAIL) and self.check_room(cfg,self.pid,106) is True)
        first=pin(self.journal.accepted_pin(cfg,self.groups[0],self.pid))
        choice='full107' if allowed else 'stop'
        record=dict(decision=self.tag,first=first,configuration=cfg,pid=self.pid,grid=plan,
                    rest=self.decision['rest'],first_seconds=elapsed,estimate_seconds=total,
                    at_ns=time.time_ns(),choice=choice)
        self.record=ident(record)
        need(self.journal.commit_once(self.decision['attempt'],record)==self.record)
        self.state=choice
        return choice

    def authorized_remaining(self,cfg,keys):
        need(self.i==1 and self.state=='full107' and cfg==self.cfg and keys==self.groups[1:])
        self.checked()
        need(self.journal.confirmed(self.decision['attempt'],self.record) is True)
        need(self.fits(106*self.charged+TAIL) and self.check_room(cfg,self.pid,106) is True)
        self.state='run'
        return True

    def accept_restricted_summary(self,cfg,t,package):
        self.checked()
        need(cfg==self.cfg and ((self.state=='stop' and self.i==1 and package.get('timing_only') is True)
                                or (self.state=='run' and self.i==107)))
        self.state='closing'
        return self.original.accept_restricted_summary(cfg,t,package)

def run241(series,reg,source,receiver,reading,observed,offers,leg_fds,cfg,original,main,oracle,
           decision,verify_owner,journal,check_room):
    # Existing custody authenticates all selected bytes, decision and issuer BEFORE import.
    need(main.identity(cfg)==reading['configuration'])
    runtime=Budget(series,original,cfg,reading,decision,verify_owner,journal,check_room)
    result=series.consume241(reg,source,receiver,reading,observed,offers,leg_fds,cfg,runtime,main,oracle)
    runtime.checked()
    need(runtime.state=='closing')
    return result
