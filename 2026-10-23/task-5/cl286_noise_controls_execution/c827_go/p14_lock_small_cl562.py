"""DRAFT isolated-copy four-second native lock holder; never a formal log."""
from pathlib import Path
import json,os,sys,time
root=Path(sys.argv[1]).resolve();log=Path(sys.argv[2]).resolve();ready=Path(sys.argv[3]).resolve()
assert log.is_relative_to(root) and ready.is_relative_to(root) and log.name=='log.md'
sys.path.insert(0,str(root/'task/amendment04'))
from cl286_controller import exclusive_writer
with exclusive_writer(log):
    with ready.open('x',encoding='utf-8') as f:json.dump(dict(pid=os.getpid(),at=time.time()),f)
    time.sleep(4)
