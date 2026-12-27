"""Virtual syscall checks only, no real journal, target, mount or registration."""
import types,hashlib,io,stat
from pathlib import Path
from types import SimpleNamespace as N
b=Path(__file__).with_name('holder.py').read_bytes()
assert hashlib.sha256(b).hexdigest()=='1cd24ed380fd6b5668aa3f2f94279d6c6b9b5f2e8a6881087a00ecf56efeb718'
a=types.ModuleType('subject')
exec(compile(b,'holder.py','exec'),vars(a))
class Virtual:
    O_DIRECTORY,O_NOFOLLOW,O_CLOEXEC,O_RDONLY,O_NONBLOCK,O_WRONLY,O_CREAT,O_EXCL=tuple(1<<i for i in range(8))
    def __init__(self):
        self.opens=[]; self.sync=[];self.changed=False;self.spent=False
    def open(self,name,flags,mode=None,dir_fd=None):
        if dir_fd==900:
            assert name=='WF7B-A13-243.spent' and mode==0o600 and flags==230
            if self.spent: raise FileExistsError()
            self.spent=True
            return 901
        assert dir_fd==(len(self.opens) or None)
        self.opens.append(name)
        assert flags==(30 if name.endswith('.csv') else 15)
        return len(self.opens)
    def fstat(self,fd):
        return N(st_mode=(stat.S_IFDIR|0o700) if fd==900 else (stat.S_IFREG|0o400),st_uid=12,
                 st_ino=1,st_dev=2,st_mtime_ns=3,st_ctime_ns=4,st_size=3)
    def stat(self,name,dir_fd,follow_symlinks):
        assert not follow_symlinks and name==self.opens[-1]
        x=self.fstat(1)
        if self.changed:x.st_ino+=1
        return x
    def fdopen(self,fd,mode,closefd):
        assert mode=='rb' and not closefd
        return io.BytesIO(b'abc')
    def close(self,fd):pass
    def geteuid(self):return 12
    def write(self,fd,data):return len(data)
    def fsync(self,fd):self.sync.append(fd)
a.os=Virtual(); a.TRAIN=a.sha(b'abc')
assert a._registry()==b'abc' and '/'.join(a.os.opens[1:])==a.PATH[1:]
a.os=Virtual();a.os.changed=True
try:a._registry()
except ValueError:pass
else:raise AssertionError()
a._spend(900,243,'c'*64)
assert a.os.sync==[901,900]
try:a._spend(900,243,'c'*64)
except FileExistsError:pass
else:raise AssertionError()
print('PASS virtual file calls: exact path, no-follow, identity change denied, exclusive journal file + directory sync, duplicate rejected.')
