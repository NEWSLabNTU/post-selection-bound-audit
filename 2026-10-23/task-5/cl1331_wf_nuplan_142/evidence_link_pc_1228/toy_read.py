"""Read-only second process. Accept one of four fixed PC toy slots only."""
from pathlib import Path
from hashlib import sha256
import json,os,sys,tracemalloc
ROOT=Path(__file__).resolve().parent/'records/pc_bytes'


def read(slot):
    if slot not in ('primary','prior','forced','bilateral'):
        raise ValueError('no such fixture')
    with (ROOT/'toy.catalog').open('rb') as f:
        catalog=f.read()
    auth=json.loads(catalog)
    key=sha256(catalog+b'\0'+slot.encode('ascii')).hexdigest()
    target=ROOT/(key+'.toy')
    start=target.stat()
    with target.open('rb') as f:
        data=f.read()
    end=target.stat()
    if (start.st_ino,start.st_size,start.st_mtime_ns)!=(end.st_ino,end.st_size,end.st_mtime_ns) or len(data)!=end.st_size:
        raise RuntimeError('unstable toy file')
    # Neither the original body nor the writer reference is an input argument.
    frame=dict(binding=auth,kind=slot,ref=key,digest=sha256(data).hexdigest(),
               length=len(data),reader=sys.version_info.major,identity=os.getpid(),
               trace_peak=tracemalloc.get_traced_memory()[1])
    sys.stdout.buffer.write(json.dumps(frame,sort_keys=True).encode('ascii')+b'\n'+data)


if __name__=='__main__':
    tracemalloc.start()
    read(sys.argv[1])
