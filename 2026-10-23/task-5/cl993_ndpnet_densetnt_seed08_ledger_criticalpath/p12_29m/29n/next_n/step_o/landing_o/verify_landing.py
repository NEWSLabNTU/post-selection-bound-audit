"""Only the new keeper boundary, in memory. No native post-wait call or transport."""
import sys, stat, hashlib
from pathlib import Path
from types import SimpleNamespace
D=Path(__file__).resolve().parent
def image(raw):
    if hashlib.sha256(raw).hexdigest()!='d1a4dac071d1f58b8e204eef25faff0e671a536bcc9c7a4c9b4624a50b7a630d':
        raise ValueError('image')
    ns={}
    exec(compile(raw,'<keeper-only>','exec',dont_inherit=True),ns)
    return SimpleNamespace(**ns)
sys.path.insert(0,str(D.parent))
from fixture_o import ck,rejected,FS
raw=(D/'held_exit.py').read_bytes()
m=image(raw)
ck('pinned signature callable',callable(m.after_wait),True)
rejected('one changed byte',lambda:image(bytes([raw[0]^1])+raw[1:]),'image')
j=m.j
class Directory(FS):
    def __init__(self,case):
        super().__init__(case)
        base=self.home+'/virtual'
        self.add(base,stat.S_IFDIR|0o700)
        self.handles[99]=[base,0,self.O_DIRECTORY]
        for part in (*m.tree.REL.split('/'),'once'):
            base+='/'+part
            self.add(base,stat.S_IFDIR|0o700)
        self.root=base+'/'
    def put(self,k,b):
        p=self.root+k
        self.add(p,stat.S_IFREG|0o600)
        self.contents[p]=b
        self.nodes[p].st_size=len(b)
    def read(self,fd,n):
        result=super().read(fd,n)
        if result and self.handles[fd][0]==self.root+'administrative':
            if self.bad=='late':self.put('failed',b'!')
            if self.bad=='drift':self.nodes[self.root+'wait'].st_ctime_ns+=1
        return result
def call(case):
    fs=Directory(case)
    h,g='5'*64,'2'*64
    report=dict(terminal='ok',worker_exit=0,sample_misses=0,unmeasured=[],failed_stages=[],
        stages={k:dict(seconds=1.,status='ok',misses=0,tree_peak_rss_bytes=1024) for k in j.LABELS})
    over=int(case=='excess')
    wait=dict(exit=0,elapsed_ns=86400*10**9+over,child_peak_kib=(32<<20)+over,user_s=1.,system_s=.5,lease=h)
    records=dict(start=dict(lease=h,generation=g,pid=11,start=7),
           claim=dict(lease=h,generation=g,pid=12,ppid=11),
           opened=dict(lease=h,roles=12,administrative=1,provider=0,extras=1),
           returned=dict(lease=h,pid=12,private=True),wait=wait,administrative=report)
    for k,v in records.items():
        if case=='missing' and k=='wait':continue
        fs.put(k,j.wire(v))
    if case=='linked':fs.nodes[fs.root+'claim'].st_nlink=2
    if case=='hold':fs.put('incomplete',b'!')
    request=j.sha(b'virtual\r\n')
    fields={'request.txt':request,'stdout.txt':j.sha(j.wire(report)+b'\n'),
            'stderr.txt':j.sha(b''),'meta.json':j.sha(b'virtual')}
    if case=='log':fields['request.txt']=j.sha(b'virtual\n')
    if case=='stdout':fields['stdout.txt']=j.sha(j.wire(report))
    last=dict(number=1 if case=='number' else 2,exit=0,start='2020-04-01T01:00:00+08:00',
              end='2020-04-02T01:00:00+08:00',fields=fields)
    idx=('DenseTNT','control-supervise','OTHER' if case=='id' else 'FICTION',j.DOMAIN,2)
    identity=m.tree.identity(fs.fstat(99))
    if case=='inode':identity=(identity[0],identity[1]+1)
    try:
        flags,key=m._join(fs,t5_fd=99,t5_identity=identity,expected=idx,
            after=(j.key(2,'FICTION','control-supervise'),last),wrapper_exit=0,request_log_pin=request,
            lease=h,generation=g,row=('DenseTNT',86400,32<<30,100,200),parent_pid=11,child_pid=12)
        ck(case+' six only',[p.removeprefix(fs.root) for p in fs.reads],
           ['start','claim','opened','returned','wait','administrative'])
        return flags,key==idx,key is None
    finally:
        ck(case+' read-only and base retained',(len(fs.writes),list(fs.handles)),(0,[99]))
        if case in ('id','number','log','inode','hold'):ck(case+' no reads',len(fs.reads),0)
        ck(case+' no extra access',set(fs.reads)-{fs.root+k for k in records},set())
ck('accepted',call('valid'),(dict(elapsed_over=False,observed_rss_over=False),True,False))
for case,reason in [('number','exit-record'),('id','index'),('log','audit'),('inode','installation'),
                    ('linked','file'),('hold','hold'),('late','hold'),('missing','FileNotFoundError'),
                    ('drift','changed'),('stdout','report-origin')]:
    rejected(case,lambda:call(case),reason)
ck('preserve both overruns without closure',call('excess'),
   (dict(elapsed_over=True,observed_rss_over=True),False,True))
ck('unchanged image',(D/'held_exit.py').read_bytes()==raw,True)
print('VIRTUAL HELD JOIN PASS. No host entry, process, ticket, journal, station or genuine marker.')
