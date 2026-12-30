"""No transport. Called with private path strings on stdin within the held callback."""
import sys,json
from pathlib import Path
from hashlib import sha256
D=Path(__file__).resolve().parent
def load(name,pin):
    path=D/(name+'.py')
    raw=path.read_bytes()
    if sha256(raw).hexdigest()!=pin:raise ValueError('pin')
    env={'__file__':str(path),'__name__':name}
    exec(compile(raw,name,'exec'),env)
    return env
def run():
    c=load('contact','be6c22a1a813633368110aae8987004f4faffaf0ebfe89b06143355b1332ecf9')
    mode,wrapper,log,request,index,rc=json.load(sys.stdin)
    path=Path(request)
    root=Path(log)
    copy=Path(wrapper).read_bytes()
    if mode in ('prepare','before'):
        if any(root.iterdir()):raise ValueError('occupied')
    if mode=='prepare':
        assemble=load('compose','99539387894477935f8f528426e8dc34c42a16eab36fc5590e92a451cdbc953e')
        b=assemble['render']()
        c['local'](b,copy,index)
        with path.open('xb') as f:f.write(b)
    raw=path.read_bytes()
    c['local'](raw,copy,index)
    if mode=='after':
        c['post'](c['sealed'](root),raw,copy,index,rc)
    elif mode not in ('prepare','before'):raise ValueError('mode')
if __name__=='__main__':
    try:run()
    except BaseException:sys.exit(1)
