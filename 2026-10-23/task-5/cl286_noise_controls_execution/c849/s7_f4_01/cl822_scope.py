"""Record observed file accesses below the approved tool boundary, omitting contents."""
import json, os, sys
from pathlib import Path
def install_scope(root):
    log=Path(root)/('CL822_SCOPE_%d.jsonl'%os.getpid())
    fd=os.open(str(log),os.O_WRONLY|os.O_CREAT|os.O_APPEND,0o600)
    seen=set()
    def hook(event,args):
        if event=='open' and isinstance(args[0],(str,bytes)):
            key=(os.fsdecode(args[0]),args[2])
            if key not in seen:
                seen.add(key);os.write(fd,(json.dumps(key,ensure_ascii=True)+'\n').encode())
    sys.addaudithook(hook)
