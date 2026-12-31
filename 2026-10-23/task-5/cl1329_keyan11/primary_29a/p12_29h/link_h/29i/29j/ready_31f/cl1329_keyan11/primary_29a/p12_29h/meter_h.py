"""Stage wall clock and process-tree measurements. All memory quantities in bytes."""
import os, time, threading
from datetime import datetime,timezone
from contextlib import contextmanager
import psutil

def utc():
    return datetime.now(timezone.utc).isoformat()

class Meter:
    def __init__(self,interval=0.02):
        self.interval=interval
        self.rows={}
        self.seen=set()
        self.peak_root=None
        self.root=psutil.Process(os.getpid())
        self.lock=threading.RLock()
        self.done=threading.Event()
        self.current=None
        self.error=None

    def new(self,label):
        self.rows[label]=dict(start=utc(),end=None,seconds=None,tree_peak_rss_bytes=None,
                              samples=0,max_processes=0,misses=0,largest_step_s=0.,status='running')
        return time.perf_counter_ns()

    def close(self,label,start,ok):
        elapsed=(time.perf_counter_ns()-start)*1.e-9
        it=self.rows[label]
        it.update(end=utc(),seconds=elapsed,status='ok' if ok else 'failed')
        it.pop('_last',None)

    def sample(self):
        with self.lock:
            active=[self.rows['total']]
            if self.current is not None:active.append(self.rows[self.current])
            try:
                group=[self.root]+self.root.children(recursive=True)
                total=0
                tick=time.perf_counter()
                for p in group:
                    info=p.memory_info()
                    total+=int(info.rss)
                    self.seen.add((p.pid,p.create_time()))
                    if p is self.root:
                        v=getattr(info,'peak_wset',None)
                        if v is not None:self.peak_root=max(int(v),self.peak_root or 0)
                for it in active:
                    it['samples']+=1
                    it['tree_peak_rss_bytes']=max(total,it['tree_peak_rss_bytes'] or 0)
                    it['max_processes']=max(it['max_processes'],len(group))
                    it['largest_step_s']=max(it['largest_step_s'],tick-it.get('_last',tick))
                    it['_last']=tick
            except (psutil.Error,OSError) as exc:
                self.error=type(exc).__name__
                for it in active:it['misses']+=1

    def poll(self):
        try:
            while not self.done.wait(self.interval):self.sample()
        except Exception as exc:
            self.error=type(exc).__name__
            self.done.set()

    @contextmanager
    def stage(self,name):
        with self.lock:
            self.current=name
            start=self.new(name)
            self.sample()
        ok=False
        try:
            yield
            ok=True
        finally:
            with self.lock:
                self.sample()
                self.close(name,start,ok)
                self.current=None
            if ok and self.error:raise RuntimeError('resource-'+self.error)

    @contextmanager
    def measure(self,report):
        start=self.new('total')
        self.sample()
        thread=threading.Thread(target=self.poll,name='tree-rss')
        thread.start()
        ok=False
        try:
            yield
            ok=True
        finally:
            self.done.set()
            thread.join()
            self.sample()
            self.close('total',start,ok and not self.error)
            report.update(stages=self.rows,period_s=self.interval,seen_processes=len(self.seen),
                          resource_error=self.error,root_lifetime_peak_wset_bytes=self.peak_root,
                          coverage='workload incl reader, excluding interpreter/imports and report export; '
                          'sampled recursive sum RSS, shared pages may repeat, short children may escape')
            if ok and self.error:raise RuntimeError('resource-'+self.error)
