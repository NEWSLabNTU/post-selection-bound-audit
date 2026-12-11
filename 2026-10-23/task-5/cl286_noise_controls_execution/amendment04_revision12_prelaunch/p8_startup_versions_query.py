"""DRAFT: read-only startup versions; no truth files or server writes."""
from pathlib import Path
import datetime,json,os,sys
def guard(event,args):
    if event=='open' and args and isinstance(args[0],(str,bytes)):
        p=Path(os.fsdecode(args[0]))
        if p.suffix.lower() in ('.h5','.hdf5'):raise RuntimeError('HDF5 access forbidden in startup version query')
        if args[2]&(os.O_WRONLY|os.O_RDWR|os.O_CREAT|os.O_TRUNC|os.O_APPEND) and p!=Path(os.devnull):raise RuntimeError('server writes forbidden')
sys.addaudithook(guard)
import numpy,h5py
print(json.dumps(dict(at=datetime.datetime.now(datetime.timezone(datetime.timedelta(hours=8))).isoformat(),python=sys.version,executable=sys.executable,numpy=numpy.__version__,h5py=h5py.__version__,truth_files_opened=0),ensure_ascii=True))
