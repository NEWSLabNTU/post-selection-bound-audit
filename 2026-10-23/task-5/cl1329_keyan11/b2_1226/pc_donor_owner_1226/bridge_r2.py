"""Owner's single parent calls this once on an independently released slot. No operation on import."""
from pathlib import Path
import datetime as dt
import hashlib, json, os, re, stat, subprocess, sys
D=Path(__file__).resolve().parent
T=D.parents[2]
LOGGER=T/'cl131_post_seed2_tools/phase_b/ssh_log.py'
REQUEST=D/'request.sh'
HOST='10.4.42.241'
LPIN='a921bbcccfaa8e6647291d72f8651666ff7786c9a075389d73f832d0a3abe3a2'
BASE='dfba735f9045777296f77e81d3420174291b8bc3eb662aad274249c7927368b3'
BOX=rb'DONOR_V1 OK rows=1 sha_match=yes box=[0-9a-f]{768}\n'
END=rb'\n\[ssh_log\] #([1-9][0-9]{0,8}) host=10\.4\.42\.241 rc=0\n'
FIELDS={'n','host','start','request_sha256','end','rc','stdout_sha256','stderr_sha256'}
def sha(b):return hashlib.sha256(b).hexdigest()
class Halt(Exception):pass
def need(b,k):
    if not b:raise Halt(k)
def render(t,pub):
    marker=b'__PUBLIC_DER_HEX__'
    need(sha(t)==BASE and t.count(marker)==1,'template')
    need(re.fullmatch(b'[0-9a-f]{844}',pub),'public')
    return t.replace(marker,pub)
def authorize_output(rc,so,se):
    need(type(rc) is int and rc==0 and se==b'','wrapper')
    matched=re.fullmatch(b'('+BOX+b')'+END,so.replace(b'\r\n',b'\n'))
    need(matched,'trailer')
    return int(matched.group(2)),matched.group(1)
def audit(request,proc,read):
    n,wire=authorize_output(*proc)
    # No directory scan. Only the four files for the number returned on this wrapper pipe.
    meta=read(n,'meta.json')
    m=json.loads(meta)
    need(type(m) is dict and set(m)==FIELDS and
         meta==json.dumps(m,indent=1).replace('\n','\r\n').encode('utf8'),'schema')
    need(type(m['n']) is int and m['n']==n and m['host']==HOST,'id')
    need(type(m['rc']) is int and m['rc']==0,'status')
    need(m['request_sha256']==sha(request),'request')
    a,b=[dt.datetime.fromisoformat(m[k]) for k in ('start','end')]
    need(a.tzinfo is not None and b.tzinfo is not None and a<=b,'time')
    need(read(n,'request.txt')==request.replace(b'\n',b'\r\n'),'script')
    plainwire=read(n,'stdout.txt')
    err=read(n,'stderr.txt')
    need(plainwire==wire and m['stdout_sha256']==sha(wire),'output')
    need(err==b'' and m['stderr_sha256']==sha(err),'error')
    # Neither a plaintext fingerprint nor a research value is retained.
    admin=dict(n=n,host=HOST,start=m['start'],end=m['end'],request_sha256=sha(request),
               meta_sha256=sha(meta),stdout_sha256=sha(wire),rc=0,rows=1,sha_match=True)
    return admin,wire
def pack(admin,wire):
    return json.dumps(admin,sort_keys=True,separators=(',',':')).encode('ascii')+b'\n'+wire
def read_here(n,name):
    leaf=LOGGER.parent/'ssh_log'/('%04d_%s'%(n,HOST))/name
    need(leaf.resolve()==leaf and stat.S_ISREG(leaf.lstat().st_mode) and leaf.stat().st_nlink==1,'path')
    return leaf.read_bytes()
def invoke(pub):
    sys.path.insert(0,str(D))
    from transfer_zero import local_console
    need(local_console(),'desktop')
    need(sha(LOGGER.read_bytes())==LPIN and LOGGER.resolve()==LOGGER,'logger')
    request=render((D/'request.sh.in').read_bytes(),pub)
    with REQUEST.open('xb') as f:
        need(f.write(request)==len(request),'write')
        f.flush()
        os.fsync(f.fileno())
    need(REQUEST.read_bytes()==request and REQUEST.resolve()==REQUEST and local_console(),'pre')
    # No direct ssh. The original logger chooses the number, writes the index and returns both streams.
    p=subprocess.run([sys.executable,'-IB','-X','utf8',str(LOGGER),HOST,'--script',str(REQUEST),'--timeout','120'],
                     cwd=T,stdin=subprocess.DEVNULL,capture_output=True)
    result=audit(request,(p.returncode,p.stdout,p.stderr),read_here)
    need(sha(LOGGER.read_bytes())==LPIN and REQUEST.read_bytes()==request,'post')
    return pack(*result)
if __name__=='__main__':
    try:
        need(sys.argv[1:]==['--released-owner-pipe'] and not sys.stdin.isatty() and not sys.stdout.isatty(),'args')
        data=invoke(sys.stdin.buffer.read(845))
        sys.stdout.buffer.write(data)
        sys.stdout.buffer.flush()
    except BaseException:
        sys.exit(23)
