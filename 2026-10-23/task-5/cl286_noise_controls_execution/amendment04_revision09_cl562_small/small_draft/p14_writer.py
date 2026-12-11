"""Scoped fault injection and raw-writer resources; restores every patched symbol."""
from pathlib import Path
import errno,json,os,resource,shutil,threading,time
import numpy as np
from p14_common import write_new
def rss():
    rows=Path('/proc/self/status').read_text().splitlines()
    return {k:int(next(r.split()[1] for r in rows if r.startswith(k+':')))*1024 for k in ('VmRSS','VmHWM')}
def wrapped(original,directory,role,seed,roles,cfg,auth,synthetic_root=None):
    case=cfg['p14']['case'];kind={('F1','A1'):'partial_ENOSPC',('F1','A2'):'MemoryError',('F1','A3'):'rename',('F2','A1'):'capacity'}.get((case,role))
    root=Path(cfg['paths']['data']);before=shutil.disk_usage(root).free;start=time.monotonic();memory=[rss()];stop=threading.Event();written=[];errors=[]
    lifetime_before=memory[0]['VmHWM']
    # Linux 4.0+: reset only this synthetic child's RSS high-water accounting.
    # No pages are cleared, reclaimed or modified by value 5.
    with Path('/proc/self/clear_refs').open('w') as f:f.write('5\n')
    memory=[rss()]
    def sample():
        while not stop.wait(.005):
            try:memory.append(rss())
            except Exception as exc:errors.append(repr(exc));return
    thread=threading.Thread(target=sample,daemon=True);thread.start()
    oldopen=Path.open;oldcat=np.concatenate;oldrename=os.rename;olddisk=shutil.disk_usage
    class Writer:
        def __init__(self,stream,path):self.stream=stream;self.path=path
        def __enter__(self):self.stream.__enter__();return self
        def __exit__(self,*a):return self.stream.__exit__(*a)
        def __getattr__(self,name):return getattr(self.stream,name)
        def write(self,data):
            if kind=='partial_ENOSPC':
                amount=max(1,len(data)//2);n=self.stream.write(data[:amount]);self.stream.flush();os.fsync(self.stream.fileno())
                if not 0<n<len(data):raise AssertionError('fault did not follow a partial write')
                written.append(dict(path=str(self.path),actual_bytes=n,requested_bytes=len(data),partial=True))
                raise OSError(errno.ENOSPC,'P14 injected after partial bytes were persisted')
            n=self.stream.write(data);written.append(dict(path=str(self.path),actual_bytes=n,requested_bytes=len(data),partial=False));return n
    def opened(path,*a,**k):
        stream=oldopen(path,*a,**k)
        if Path(path).name.startswith('.'+role+'.npz.') and Path(path).name.endswith('.tmp') and Path(path).resolve().is_relative_to(root.resolve()):return Writer(stream,path)
        return stream
    def concat(*a,**k):raise MemoryError('P14 injected writer concatenate failure')
    def rename(src,dst):raise OSError(errno.EIO,'P14 injected raw rename failure')
    def lowspace(path):
        original=olddisk(path);return type(original)(original.total,original.total-cfg['free_bytes'],cfg['free_bytes'])
    result=None
    try:
        Path.open=opened
        if kind=='MemoryError':np.concatenate=concat
        if kind=='rename':os.rename=rename
        if kind=='capacity':shutil.disk_usage=lowspace
        result=original(directory,role,seed,roles,cfg,auth,synthetic_root=synthetic_root)
        return result
    finally:
        Path.open=oldopen;np.concatenate=oldcat;os.rename=oldrename;shutil.disk_usage=olddisk
        stop.set();thread.join();memory.append(rss());after=olddisk(root).free
        write_new(Path(directory)/(role+'.raw_resources.json'),dict(case=case,role=role,fault=kind,result=result,seconds=time.monotonic()-start,free_before=before,free_after=after,stream_writes=written,actual_stream_bytes=sum(r['actual_bytes'] for r in written),writer_peak_rss_bytes=memory[-1]['VmHWM'],lifetime_hwm_before_reset=lifetime_before,interval_sampled_peak_rss_bytes=max(m['VmRSS'] for m in memory),process_hwm_before=memory[0]['VmHWM'],process_hwm_after=memory[-1]['VmHWM'],process_ru_maxrss_bytes=resource.getrusage(resource.RUSAGE_SELF).ru_maxrss*1024,sample_interval_seconds=.005,samples=len(memory),sampling_errors=errors,measurement_limit='Linux own-process VmHWM reset with clear_refs=5 immediately before writer; includes retained search buffers and measurement harness, excludes earlier peak history. Actual support is checked only during separately approved execution; reset failure stops.'))
