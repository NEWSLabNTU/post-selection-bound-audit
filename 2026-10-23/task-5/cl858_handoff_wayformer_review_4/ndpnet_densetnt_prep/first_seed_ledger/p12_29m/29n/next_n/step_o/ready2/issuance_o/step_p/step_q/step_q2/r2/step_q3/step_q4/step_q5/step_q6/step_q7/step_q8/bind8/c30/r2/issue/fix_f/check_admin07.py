from pathlib import Path,PurePosixPath as P
from hashlib import sha256
from types import SimpleNamespace as NS
from io import BytesIO
import json,stat
s=Path(__file__).with_name('observe07.sh').read_bytes()
assert sha256(s).hexdigest()=='4d644d05f1d3d6bff3747695813a138dfd2ebd4ce895da07fbd11e4142edd3ae'
b='\n'.join(s.decode().splitlines()[4:-1]).replace('__BOUND_CHANNEL_SHA__','a'*64)
compile(b,'observe','exec')
ns={}
exec(b[:b.index('try:observe()')],ns)
def test(corrupt):
    rows=[]
    prev=sha256(b'').hexdigest()
    for i,v in enumerate((['scope','HIDDEN'],['decision','parent','probe',True,0],['barrier',dict(phase='before')],['decision','parent','popen',True,0],['spawn',99],['decision','child','ready',True,1],['decision','child','unlisted',False,2],['exit',99,1],['stopped','before',99,2,['deny']]),1):
        raw=json.dumps([i,prev,3,*v],separators=(',',':')).encode()+b'\n'
        rows.append(raw)
        prev=sha256(raw).hexdigest()
    data=b''.join(rows)
    if corrupt:data=data.replace(b'HIDDEN',b'ALTERE')
    def st(d):return NS(st_dev=1,st_ino=2,st_mtime_ns=3,st_size=len(data),st_uid=1000090,st_mode=stat.S_IFDIR|0o700 if d else stat.S_IFREG|0o600,st_nlink=1)
    class MockPath(type(P('/'))):
        def resolve(self,strict):return self
        def lstat(self):
            if self.name in ('limits.json','end.json'):raise FileNotFoundError
            return st(not self.suffix)
    class File(BytesIO):
        def fileno(self):return 1
    def access(p,mode):
        assert p.name=='ndq3-'+'a'*64+'.journal'
        return 1
    out=[]
    ns.update(Path=MockPath,print=out.append,os=NS(uname=lambda:NS(nodename='newslab-server-241'),getuid=lambda:1000090,geteuid=lambda:1000090,
        O_RDONLY=0,O_NOFOLLOW=1,O_NONBLOCK=2,O_CLOEXEC=4,open=access,fdopen=lambda *a:File(data),fstat=lambda x:st(False)))
    ns['observe']()
    assert len(out)==1 and 'HIDDEN' not in out[0]
    m=json.loads(out[0])
    assert len(m)==22 and m['first']=='deny_unlisted' and m['phase']=='before' and m['exit'] and m['spawn'] and not m['end']
test(False)
try:test(True)
except ValueError:print('expected first denial and exit flags observed; corrupted predecessor rejected; synthetic only')
else:raise AssertionError
