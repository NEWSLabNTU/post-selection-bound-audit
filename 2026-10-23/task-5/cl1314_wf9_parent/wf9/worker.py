"""No public CLI. Supervisor supplies original authorization and in-domain registry."""
import os
import sys
from pathlib import Path
from .operator9 import (RUN,REQUEST,CLAIMS,STAGE,EXCLUDED,WLIST,COMMON,MANIFEST,
                        check_cpu,need,put,sync,private,identity,dataset,identifiers,now)

class Authority:
    def __init__(self,parent,scope,original,ids,w,ds,read,build):
        self.parent,self.scope,self.original,self.ids=parent,scope,original,ids
        self.writer,self.ds,self.read,self.build=w,ds,read,build
        self.root=Path(scope.private_parent)/RUN
        self.sent=self.returned=0
        self.state='new'
        self.receipt=None
        self.prefix=[]
        self.index=None
        self.reason='SOURCE'
    def at(self,i,reason):
        self.index,self.reason=i,reason
    def verified(self,i,sid,event):
        self.at(i,'PREFIX_WRITE')
        n=len(self.prefix)
        need(self.ids[n]==i and self.returned==n+1)
        self.prefix.append(put(self.root/('verified_%02d.json'%n),
            dict(start=self.start,superset_index=i,sid=sid,event=event)))
    def precheck_all(self,original,exclusions,ds,writer,build,common):
        need(self.state=='new' and original is self.original and exclusions==self.ids)
        need(ds is self.ds and writer is self.writer and build==self.build and common==COMMON)
        private(self.root.parent)
        need(not os.path.lexists(self.root))
        self.paths={i:Path(self.scope.locations[i]['path']) for i in self.ids}
        self.stamps={i:identity(p) for i,p in self.paths.items()}
        # Trusted original issuer must prove byte identity and stability through the entire call.
        # An unchanged timestamp or a digest copied from the locator is insufficient.
        need(self.parent.verify_locked_origin(self.scope,build,dict(self.stamps)) is True)
        self.state='verified'
        return True
    def prelog_once(self,run,exclusions):
        need(self.state=='verified' and run==RUN and exclusions==self.ids)
        self.state='claiming'
        need(self.parent.claim_original_once(self.scope,RUN,self.build,os.getpid()) is True)
        self.root.mkdir(mode=0o700)
        sync(self.root.parent)
        private(self.root)
        start=dict(run=RUN,time=now(),pid=os.getpid(),request=REQUEST,claims=CLAIMS,
                   owner=self.scope.owner_sha,review=self.scope.review_sha,build=self.build,
                   stage=STAGE,excluded=EXCLUDED,manifest=MANIFEST,
                   purpose='WF9 input exception check only, clear future immediately after deserialization',
                   files=[dict(index=i,path=str(self.paths[i]),sha256=self.scope.source_sha[i]) for i in self.ids])
        self.start=put(self.root/'start.json',start)
        self.state='reading'
        return True
    def read_one_original(self,i,sid):
        need(self.state=='reading' and self.sent==self.returned<9 and i==self.ids[self.sent])
        need(sid==self.original[i]['sid'])
        p=self.paths[i]
        need(identity(p)==self.stamps[i])
        self.writer.CURRENT['key']=sid
        self.sent+=1
        scene=self.read(str(p.parent),{p.name:''},p.name)
        self.returned+=1
        # The calling nine.check_nine immediately invokes P5 clear_future before any scene lookup.
        return scene
    def empty_mask_only(self,exc,common):
        from .input_exclusion import allowed_empty_mask
        need(self.state=='reading' and common==COMMON and self.sent==self.returned)
        i=self.ids[self.returned-1]
        need(identity(self.paths[i])==self.stamps[i])
        result=allowed_empty_mask(exc,common)
        need(result is not None and result['line']==197 and result['function']=='<listcomp>')
        return result
    def keep_private_records_once(self,traces):
        need(self.state=='reading' and self.sent==self.returned==9)
        need(list(traces)==[(i,self.original[i]['sid']) for i in self.ids])
        need(not sys.modules['torch'].cuda.is_initialized())
        need(all(identity(self.paths[i])==self.stamps[i] for i in self.ids))
        need(self.parent.recheck_locked_origin(self.scope,dict(self.stamps)) is True)
        rows=list(self.prefix)
        need(len(rows)==9)
        self.receipt=put(self.root/'exceptions.json',dict(run=RUN,start=self.start,rows=rows))
        self.state='recorded'
        return True
    def close_actual_read_count(self,count):
        need(self.state in ('reading','recorded'))
        ok=self.state=='recorded' and count==self.returned==self.sent==9 and self.receipt is not None
        failure=None if ok else self.reason
        self.end=put(self.root/'end.json',dict(run=RUN,pid=os.getpid(),start=self.start,time=now(),
                     verified=self.prefix,failed_index=self.index,reason=failure,attempted=self.sent,returned=self.returned,completed_in_checker=count,
                     unresolved=self.sent!=self.returned or count!=self.returned,
                     scoring_reads=0,evidence=self.receipt,inner_complete=ok))
        if not ok:self.parent.failed(count,len(self.prefix),failure,self.end)
        self.state='closed' if ok else 'hold'
        return ok

def worker(parent):
    """Fail closed. No stdout, exception detail, private paths or retry."""
    try:
        check_cpu()
        scope=parent.original_scope(RUN,REQUEST,CLAIMS,STAGE,EXCLUDED,WLIST)
        need(parent.authenticated_originals(scope,os.getpid()) is True)
        need(all(len(x)==64 and len(set(x))>1 and bytes.fromhex(x).hex()==x
                 for x in (scope.owner_sha,scope.review_sha)))
        from . import nine,native_exception
        original,ids=identifiers(scope)
        w,ds,reader,build=dataset()
        gate=Authority(parent,scope,original,ids,w,ds,reader,build)
        nine.check_nine(gate,original,ids,ds,w,native_exception,build,COMMON)
        need(gate.state=='closed')
        need(parent.keep_admin_only(dict(run=RUN,pid=os.getpid(),count=9,exceptions=9,
             build=build,start=gate.start,end=gate.end,evidence=gate.receipt,scoring_reads=0)) is True)
    except BaseException:
        raise SystemExit(41) from None

def reconcile(parent,child):
    """For the authenticated original supervisor, only for its own already-started worker."""
    need(parent.original_child(RUN,child) is True)
    rc=child.wait()
    need(parent.keep_raw_once(RUN,child.pid,rc,now()) is True)
    need(type(rc) is int and rc==0)
    raw=parent.authenticated_admin(RUN,child.pid)
    need(set(raw)=={'run','pid','count','exceptions','build','start','end','evidence','scoring_reads'})
    need(raw['run']==RUN and raw['pid']==child.pid and raw['count']==raw['exceptions']==9 and raw['scoring_reads']==0)
    need(parent.match_private_receipts_once(raw) is True)
    # The outside collector must also match genuine supervisor and shell exits before acceptance.
    return raw
