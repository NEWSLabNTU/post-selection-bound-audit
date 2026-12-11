"""Observe actual raw-file writes without injecting historical writer failures."""
import json
import os
from pathlib import Path
import resource
import shutil
import threading
import time
from p14_common import write_new

def rss():
    rows=Path('/proc/self/status').read_text().splitlines()
    return {key:int(next(line.split()[1] for line in rows if line.startswith(key+':')))*1024 for key in ('VmRSS','VmHWM')}

def wrapped(original,directory,role,seed,roles,cfg,auth,synthetic_root=None):
    root=Path(cfg['paths']['data']).resolve()
    before=shutil.disk_usage(root).free
    start=time.monotonic()
    lifetime=rss()['VmHWM']
    with Path('/proc/self/clear_refs').open('w') as f:
        f.write('5\n')
    memory=[rss()]
    errors=[]
    writes=[]
    stop=threading.Event()
    def sample():
        while not stop.wait(.005):
            try:memory.append(rss())
            except Exception as exc:
                errors.append(repr(exc));return
    thread=threading.Thread(target=sample,daemon=True)
    thread.start()
    oldopen=Path.open
    class Count:
        def __init__(self,stream,path):self.stream=stream;self.path=path
        def __enter__(self): self.stream.__enter__();return self
        def __exit__(self,*args):return self.stream.__exit__(*args)
        def __getattr__(self,name):return getattr(self.stream,name)
        def write(self,data):
            n=self.stream.write(data)
            writes.append(dict(path=str(self.path),actual_bytes=n,requested_bytes=len(data),partial=False))
            return n
    def opened(path,*args,**kwargs):
        stream=oldopen(path,*args,**kwargs)
        if path.name.startswith('.'+role+'.npz.') and path.name.endswith('.tmp') and path.resolve().is_relative_to(root):
            return Count(stream,path)
        return stream
    result=None
    try:
        Path.open=opened
        result=original(directory,role,seed,roles,cfg,auth,synthetic_root=synthetic_root)
        return result
    finally:
        Path.open=oldopen
        stop.set();thread.join()
        memory.append(rss())
        write_new(Path(directory)/(role+'.raw_resources.json'),dict(case=cfg['p14']['case'],role=role,fault=None,result=result,seconds=time.monotonic()-start,free_before=before,free_after=shutil.disk_usage(root).free,stream_writes=writes,actual_stream_bytes=sum(w['actual_bytes'] for w in writes),writer_peak_rss_bytes=memory[-1]['VmHWM'],lifetime_hwm_before_reset=lifetime,interval_sampled_peak_rss_bytes=max(m['VmRSS'] for m in memory),process_hwm_before=memory[0]['VmHWM'],process_hwm_after=memory[-1]['VmHWM'],process_ru_maxrss_bytes=resource.getrusage(resource.RUSAGE_SELF).ru_maxrss*1024,sample_interval_seconds=.005,samples=len(memory),sampling_errors=errors))
