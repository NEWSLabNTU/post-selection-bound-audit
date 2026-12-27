"""Mixin for QualificationPorts.original. The original issuer alone authorizes and prelogs."""
import os
import pwd
import resource
import socket
import sys
import threading
from .cursor import BUILD,SEEDS,Cursor,need,registry,sha,wire
from .p5_cpu import dataset

_lock=threading.Lock()
_claimed=False

def _runtime():
    need(socket.gethostname()=='newslab-server-241' and os.getuid()==os.geteuid()==1000090)
    need(pwd.getpwuid(os.geteuid()).pw_name=='thsxw' and os.environ['CUDA_VISIBLE_DEVICES']=='')
    need(sys.flags.isolated and sys.dont_write_bytecode and not sys.flags.optimize)
    need(resource.getrlimit(resource.RLIMIT_CORE)[0]==0)
    need(not os.getenv('LD_PRELOAD') and not os.getenv('LD_LIBRARY_PATH'))
    need(all(os.path.samefile('/proc/self/fd/'+str(i),os.devnull) for i in (1,2)))

def _roster(r):
    return sha(wire([r.ids,r.source,r.lexical,r.store])[:-1])

def _identity(r):
    return sha(wire([r.population,r.universe,r.cache,r.build,sorted(r.traces.items())]))

class ScanOrigin:
    def bind_scan_metadata(self,stage_bytes,excluded_bytes,release_bytes,wf9_start):
        # Restricted metadata already authenticated by the original issuer. No opening here.
        need(not hasattr(self,'_wf_scan_state'))
        self._wf_scan_state='hold'
        self._wf_records=registry(stage_bytes,excluded_bytes,release_bytes,wf9_start)
        self._wf_scan_state='metadata'

    def _live(self,t):
        obj=t.unopened
        a=obj.site.auth
        need(t is self._wf_ticket and t is a._reservation and a.original is self)
        need(t.seed==obj.seed in SEEDS and obj.state=='opening' and t.pid==os.getpid())
        need(t.committed is True and t.purpose=='first_read_W3_12b' and t.digest==self._wf_prelog)

    def match_prenative_projection(self,t,rows):
        need(self._wf_scan_state=='metadata')
        self._wf_scan_state='hold'
        _runtime()
        self._wf_ticket=t
        self._wf_prelog=t.digest
        self._live(t)
        need(t.all_prelabel_before_access is True and t.prior_source_accesses==0 and sha(t.raw)==t.digest)
        b=t.seals[t.seed]
        need(t.seed==b['seed'] and t.order==b['order'] and set(t.seals)==set(SEEDS))
        r=t.unopened.r
        need(r.build==BUILD and r.eligibility is None)
        need(_identity(r)==b['identity']==t.identity and _roster(r)==b['roster']==t.roster)
        need(len(rows)==len(r.population)==len(r.universe)==5867)
        need(len(r.cache)==len(r.ids)==len(r.store)==len(r.source)==len(r.lexical)==5858)
        need(set(r.store)==set(range(5858)) and len(r.traces)==9)
        lex={sid:i for i,sid in enumerate(sorted(r.universe,key=str.encode))}
        kept=0
        for rec,row,meta in zip(self._wf_records,rows,r.population):
            i,sid,ego=rec.i,rec.sid,rec.ego
            need(r.universe[i]==meta['sid']==row['scenario_id']==sid and row['superset_index']==i)
            need(row['sdc_id']==meta['sdc_id']==meta['source_sdc']==ego and meta['anchor']==20)
            need(row['cached'] is (not rec.excluded))
            if rec.excluded:
                need(set(row)=={'scenario_id','sdc_id','superset_index','cached'})
                need(meta['native_exception']==r.traces[i,sid] and r.traces[i,sid]['build']==BUILD)
            else:
                need(set(row)=={'scenario_id','sdc_id','superset_index','cached','anchor_us'})
                need(type(row['anchor_us']) is int and meta['native_exception'] is None)
                need(r.ids[kept]==r.cache[r.store[kept]]==sid and r.source[kept]==i and r.lexical[kept]==lex[sid])
                kept+=1
        need(kept==5858)
        self._wf_rows=rows
        self._wf_rows_sha=sha(wire(rows))
        self._wf_scan_state='matched'
        return True

    def claim_bound_scan_once(self,t,rows):
        global _claimed
        with _lock:
            need(not _claimed)
            _claimed=True
        need(self._wf_scan_state=='matched')
        self._wf_scan_state='hold'
        self._live(t)
        need(t.unopened.site.auth._scan_taken is True)
        need(rows is self._wf_rows and sha(wire(rows))==self._wf_rows_sha)
        need(_identity(t.unopened.r)==t.identity and _roster(t.unopened.r)==t.roster)
        writer,ds=dataset()
        self._cursor=Cursor(self,t,self._wf_records,writer)
        self._wf_scan_state='claimed'
        return ds,self._cursor

    def take_scan_completion(self,seed,proof):
        # Called exactly once inside the real issuer's confirm_qualification.
        need(self._wf_scan_state=='claimed')
        self._wf_scan_state='hold'
        self._live(self._wf_ticket)
        need(self._cursor._state=='closed' and seed==self._wf_ticket.seed and proof==self._eof)
        need(sha(wire(self._wf_rows))==self._wf_rows_sha)
        need(_identity(self._wf_ticket.unopened.r)==proof['identity'])
        need(_roster(self._wf_ticket.unopened.r)==proof['roster'])
        self._wf_scan_state='confirmed'
        return dict(proof,source_order=self._source_order)
