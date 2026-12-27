import os,sys,time
from pathlib import Path
d=Path.cwd();f=d/'python3.10x';f.write_text('x')
for name,fn in (('file symlink',lambda:os.symlink('python3.10x',d/'pyl')),('hardlink',lambda:os.link(f,d/'pyh'))):
    try:fn();print(name,'ok',(d/'pyl').resolve() if 'sym' in name else os.stat(d/'pyh').st_nlink)
    except OSError as e:print(name,'refused',e.winerror)
import _winapi
t=d/'target';t.mkdir(exist_ok=True)
try:_winapi.CreateJunction(str(t),str(d/'junc'));print('junction',(d/'junc').resolve()==t)
except OSError as e:print('junction refused',e.winerror)
a=os.lstat(f);fd=os.open(f,os.O_RDONLY);b=os.fstat(fd);os.close(fd)
print([(k,getattr(a,k)==getattr(b,k)) for k in ('st_dev','st_ino','st_nlink','st_size','st_mtime_ns','st_ctime_ns','st_mode')],a.st_mode,b.st_mode,sys.version)
