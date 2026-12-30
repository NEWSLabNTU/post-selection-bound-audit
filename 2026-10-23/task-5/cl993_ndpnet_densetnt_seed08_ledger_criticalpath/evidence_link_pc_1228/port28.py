"""No entrypoint. Accept only an authenticated handoff in the original operator's presence."""
import hashlib,json,os,re,stat,subprocess,sys
from pathlib import Path

def legal(flag):
    if not flag:
        raise ValueError('HOLD')

def checked_file(p,limit):
    u=p.lstat()
    legal(stat.S_ISREG(u.st_mode) and u.st_nlink==1 and not (getattr(u,'st_file_attributes',0)&1024))
    legal(u.st_size<=limit and p.resolve(strict=True)==p)
    b=p.read_bytes()
    v=p.lstat()
    legal(os.path.samestat(u,v) and u.st_mtime_ns==v.st_mtime_ns and u.st_size==len(b)==v.st_size)
    return b

def write_new(p,b):
    with p.open('xb') as stream:
        legal(stream.write(b)==len(b))
        stream.flush()
        os.fsync(stream.fileno())

class Original:
    def __init__(self,home,work,wrapper,host,signature,request_sha,wrapper_sha,release_lookup):
        self.home,self.work,self.w,self.host=home,work,wrapper,host
        self.file=work/'ACK28_once.sh'
        self.receipts=work/'records'
        self.release_pin,self.approved_request,self.wrapper_pin=signature,request_sha,wrapper_sha
        self.handoff=release_lookup
        self.paths_used=False
        self.called=False
        self.locked=False
        legal(work.resolve(strict=True)==work and self.receipts.resolve(strict=True)==self.receipts)
        legal(self.home==Path.cwd().resolve() and work.is_relative_to(home) and wrapper.is_relative_to(home))
    def paths(self):
        legal(not self.paths_used)
        self.paths_used=True
        return str(self.file),str(self.w),self.host
    def request(self):
        return checked_file(self.file,16384)
    def wrapper(self):
        return checked_file(self.w,65536)
    def claim(self,tag,sig,pin):
        legal(tag=='DENSE241_ACK28_01' and sig==self.release_pin and pin==self.approved_request)
        for n in ('spent','local','out','err','status'):
            legal(not os.path.lexists(self.receipts/('ACK28.'+n)))
        write_new(self.receipts/'ACK28.spent',(tag+' '+sig+' '+pin+'\n').encode('ascii'))
        self.locked=True
    def original(self,argv):
        legal(self.locked and not self.called)
        self.called=True
        legal(argv==[sys.executable,'-B',str(self.w),self.host,'--script',str(self.file),'--timeout','160'])
        legal(hashlib.sha256(self.request()).hexdigest()==self.approved_request)
        legal(hashlib.sha256(self.wrapper()).hexdigest()==self.wrapper_pin)
        return subprocess.run(argv,cwd=self.home,capture_output=True,check=False)
    def retain(self,p):
        for n,b in [('local',str(p.returncode).encode('ascii')),('out',p.stdout),('err',p.stderr)]:
            write_new(self.receipts/('ACK28.'+n),b)
    def only_this_receipt(self,n,host):
        legal(self.called and self.host==host and type(n) is int and n>0)
        here=self.w.parent/'ssh_log'/('%04d_%s'%(n,host))
        return tuple(checked_file(here/leaf,cap) for leaf,cap in
                     [('meta.json',4096),('stdout.txt',512),('stderr.txt',4096)])
    def retain_status(self,z):
        write_new(self.receipts/'ACK28.status',json.dumps(z,sort_keys=True).encode('ascii'))
