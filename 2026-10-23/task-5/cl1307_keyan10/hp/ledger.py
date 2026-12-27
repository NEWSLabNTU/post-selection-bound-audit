"""HP07 PC plan and locked original-domain object counter. Never export the member journal."""
from contextlib import contextmanager
import os,stat,hashlib,time
from cl1307_hp_combo.combo import Pin
from cl1307_hp_heldout.pins import PINS,COMMON
from cl1307_hp_heldout.sources import ROOT,PRIVATE,weight_path
from .receipt import RUN,SEEDS,wire,need
GRANT="694e88974a714099b6ee21c33d5b35c02273dbaeb25a4b229f271fab0ef949f6"
KEYS="9fd7d17678a48398ce02ac1a0e49df69750b2e44afe9da3e0d4733f9db2d5c6d"
PACKAGES=('44f6d5c49db2d370b518416f029064d12520ce2785f5d10366ef49c6d9eb6c43',
'e86f6042ce6cf6e9735b8d898fdd3e33da6e79799657a294a6a5c8b4a1d31fec',
'5040d6e56bcfee38a8e079eac8658d883876d0e5161e992271521f334ffaf5dd')
def pin(s):
    p=PINS[s]
    return Pin(GRANT,s,PACKAGES[SEEDS.index(s)],KEYS,p['a1'],p['checkpoint_sha256'],p['config'])
def plan():
    p=PINS[SEEDS[0]]
    yield 'H','attributes',ROOT+'/inputs/window_attributes.csv',p['window_attributes_sha256'],1
    yield 'H','cache',ROOT+'/cache',p['cache_header_sha256']+'+'+p['cache_windows_sha256'],9636
    yield 'H','common',PRIVATE+'/common.npz',COMMON,1
    for s in SEEDS:
        p=PINS[s]
        yield 'H','ledger_%d'%s,p['ledger_dir'],p['ledger_header_sha256']+'+'+p['ledger_index_sha256'],4819
        yield 'H','a1_%d'%s,PRIVATE+'/system_%d.npz'%s,p['a1'],1
        yield 'H','fit_%d'%s,ROOT+'/inputs/handoffs/s%d.bin'%s,p['fit'],1
        yield 'H','combo_%d'%s,'/home/thsxw/cl131/cl1005_multiobj/heldout/prelabel/a1/prelabel_%d.npz'%s,pin(s).package_sha256,1
    for s in SEEDS:yield 'pair','weight_%d'%s,weight_path(s),PINS[s]['checkpoint_sha256'],1
class Ticket:
    def __init__(self,book):self.book,self.stage=book,1
    def authorized_before_open(self):return self.stage==1
    def accept_descriptor(self,fd,st):
        need(self.stage==1 and st==os.fstat(fd) and stat.S_ISREG(st.st_mode))
        key=(st.st_dev,st.st_ino)
        need(key not in self.book.inodes)
        self.book.inodes.add(key)
        self.stage=2
        return True
    def verified(self):
        need(self.stage==2);self.stage=3
        return True
    def closed_and_recorded(self):return self.stage==4
class Counter:
    def __init__(self,root,seed=None):
        self.seed=seed;self.paths=set();self.inodes=set();self.seq=0
        self.rows=[v for v in plan() if (v[0]=='H' if seed is None else v[1]=='weight_%d'%seed)]
        self.total=sum(x[-1] for x in self.rows)
        self.fd=os.open(('H' if seed is None else str(seed))+'.events',
            os.O_WRONLY|os.O_CREAT|os.O_EXCL|os.O_APPEND|os.O_NOFOLLOW,0o600,dir_fd=root)
        os.fsync(root);self.chain=bytes.fromhex(GRANT);self.note('START','-',0)
    def note(self,event,key,idx):
        b=wire([time.time_ns(),os.getpid(),event,key,idx,self.seq,self.chain.hex()])
        self.chain=hashlib.sha256(b).digest()
        need(os.write(self.fd,b)==len(b))
        if event!='OK' or idx==0:os.fsync(self.fd)
    @contextmanager
    def member(self,run,phase,item,path,h):
        try:
            need(run==RUN and self.seq<self.total and path not in self.paths)
            # common comes between the cache manifests and their authenticated members
            i={3:9637}.get(self.seq,self.seq-1 if 4<=self.seq<=9637 else self.seq) if self.seed is None else self.seq
            for a,b,root,expect,n in self.rows:
                if i<n:break
                i-=n
            key=item if self.seed is None else item+'_%d'%self.seed
            need((a,b)==(phase,key))
            if n==1:need((path,h)==(root,expect))
            elif i<2:
                need(h==expect.split('+')[i])
                need(path==root+('/HEADER.json' if not i else ('/WINDOWS.jsonl' if n==9636 else '/LEDGER.jsonl')))
            else:
                need(path.startswith(root+'/w/') and len(bytes.fromhex(h))==32)
                need(path.endswith('.json' if n==9636 and i%2==0 else '.npz'))
            self.paths.add(path);self.seq+=1
            self.note('CONSUME',key,i);t=Ticket(self)
            yield t
            need(t.stage==3)
            self.note('OK',key,i)
            t.stage=4
        except BaseException:
            self.note('STOP','-',0);raise
    def close(self):
        need(self.seq==len(self.inodes)==self.total)
        self.note('CLOSED','-',0)
        os.close(self.fd);self.fd=None
        return self.chain.hex()
