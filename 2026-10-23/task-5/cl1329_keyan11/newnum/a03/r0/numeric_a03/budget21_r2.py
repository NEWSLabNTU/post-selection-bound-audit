"""Proposed E9-only adapter for existing 241 custody. No key, grant, or command.
All runtime and decision material is supplied by the authenticated original operator.
No group values enter the budget policy. A missing authorization never means continue.
"""
from hashlib import sha256
from pathlib import Path
import json, math, os, time, resource

SERIES='2db37581577595ba56c093c074aca9c1ea4acbb85ae5027d08479ea8f53d3b2f'
GRID='55a7608372c08aaafd3dfcb8ab2c4556d967dab8472f8a1381c1bdca521b1952'
LIMIT=64*3600
TAIL=2*3600

def need(v):
    if not v: raise RuntimeError('HOLD E9 budget')

def ident(x):
    return sha256(json.dumps(x,sort_keys=True,separators=(',',':'),allow_nan=False).encode()).hexdigest()

def pin(x):
    need(type(x) is str and len(x)==64 and all(i in '0123456789abcdef' for i in x) and int(x,16)>0)
    return x

def quote(i,g):
    need(type(i) is type(g) is int and min(i,g)>0)
    return (2*i+267*g+1999999999)//2000000000+TAIL

def peak():
    k=resource.getrusage(resource.RUSAGE_SELF).ru_maxrss
    need(k>0)
    return k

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
        self.init_ns=None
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
        need(d['rule']=='ceil(I+133.5G)+7200' and d['limit_s']==LIMIT and d['overhead_s']==TAIL)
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

    def cache_ready(self,ns):
        self.checked()
        need(type(ns) is int and ns>0 and self.i==0 and self.init_ns is None)
        self.init_ns=ns
        self.original.cache_ready(ns/1e9,peak())
        need(self.check_room(self.cfg,self.pid,107) is True)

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

    def confirm_signed_budget(self,cfg,group_ns,plan):
        need(self.i==1 and self.state=='first' and (cfg,plan)==(self.cfg,GRID))
        self.state='deciding'
        self.checked()
        total=quote(self.init_ns,group_ns)
        elapsed=(self.init_ns+group_ns)/1e9
        self.charged=group_ns*1.25/1e9
        need(elapsed<=time.monotonic()-self.started)
        allowed=(self.decision['mode']=='preapproved_conditional_106' and total<=LIMIT and
                 self.fits(106*self.charged+TAIL) and self.check_room(cfg,self.pid,106) is True)
        first=pin(self.journal.accepted_pin(cfg,self.groups[0],self.pid))
        choice='full107' if allowed else 'stop'
        record=dict(decision=self.tag,first=first,configuration=cfg,pid=self.pid,grid=plan,
                    rest=self.decision['rest'],first_seconds=elapsed,estimate_seconds=total,
                    init_seconds=self.init_ns/1e9,group_seconds=group_ns/1e9,peak_kib=peak(),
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
