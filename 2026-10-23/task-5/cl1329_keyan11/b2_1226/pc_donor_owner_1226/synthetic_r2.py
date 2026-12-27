"""Purely local synthetic pipes and memory logs. Never launches a logger or opens a window."""
import datetime,hashlib,json,re,sys
from pathlib import Path
D=Path(__file__).resolve().parent
sys.path.insert(0,str(D))
import bridge_r2 as b, display_r2 as v, synthetic as s
def mock(request,wire):
    n=18765
    crlf=lambda x:x.replace(b'\n',b'\r\n')
    meta=dict(n=n,host=b.HOST,start='2026-12-26T03:04:05+08:00',
              request_sha256=b.sha(request),end='2026-12-26T03:04:08+08:00',rc=0,
              stdout_sha256=b.sha(wire),stderr_sha256=b.sha(b''))
    encode=lambda m:crlf(json.dumps(m,indent=1).encode('utf8'))
    files={'meta.json':encode(meta),'request.txt':crlf(request),'stdout.txt':wire,'stderr.txt':b''}
    out=crlf(wire+b'\n[ssh_log] #18765 host=10.4.42.241 rc=0\n')
    return files,(0,out,b''),meta,encode
def simulate(req,files,proc):
    def read(n,name):
        if n!=18765:raise AssertionError()
        return files[name]
    return b.audit(req,proc,read)
def box():
    pub=sys.stdin.buffer.read(845)
    req=b.render((D/'request.sh.in').read_bytes(),pub)
    key=D/'records/fixture_public_r2.der'
    with key.open('xb') as f:f.write(bytes.fromhex(pub.decode('ascii')))
    row=s.r.extract(s.fixture(),s.sha(s.fixture()))
    cipher=s.r.encrypt(r'C:\Program Files\Git\usr\bin\openssl.exe',str(key),row,{})
    wire=b'DONOR_V1 OK rows=1 sha_match=yes box='+cipher.hex().encode()+b'\n'
    files,proc,_,_=mock(req,wire)
    admin,exact=simulate(req,files,proc)
    sys.stdout.buffer.write(b.pack(admin,exact))
def viewer():
    def paint(line):
        if line and line.encode('ascii')!=s.r.extract(s.fixture(),s.sha(s.fixture())):raise ValueError()
    screen=v.Screen(lambda:True,v.say,lambda:bytearray(sys.stdin.buffer.read(201)),paint)
    screen.ready()
    screen.mask(sys.stdin.buffer.readline(6))
    screen.click()
    screen.close()
def check():
    def ck(k,g,w):
        print(k,'observed',g,'expected',w,flush=True)
        if g!=w:raise SystemExit(2)
    t=(D/'request.sh.in').read_bytes()
    req=b.render(t,b'0'*844)
    wire=b'DONOR_V1 OK rows=1 sha_match=yes box='+b'a'*768+b'\n'
    files,proc,meta,encode=mock(req,wire)
    a,w=simulate(req,files,proc)
    ck('binding',b.sha(b.LOGGER.read_bytes()),b.LPIN)
    ck('returned_number',a['n'],18765)
    ck('meta_exact',a['meta_sha256'],b.sha(files['meta.json']))
    ck('wire_match',w==wire,True)
    ck('single_public_field',req.replace(b'0'*844,b'__PUBLIC_DER_HEX__')==t,True)
    ck('status_only',set(a)=={'n','host','start','end','request_sha256','meta_sha256','stdout_sha256','rc','rows','sha_match'},True)
    def expect(name,tag,fs=files,p=proc):
        try:simulate(req,fs,p)
        except b.Halt as ex:got=str(ex)
        else:got='accepted'
        ck(name,got,tag)
    for field,value,tag in [('n',23,'id'),('host','bad','id'),('rc',False,'status'),('rc','timeout','status'),
                         ('rc',1,'status'),('request_sha256','x','request'),('stdout_sha256','x','output'),
                         ('stderr_sha256','x','error'),('end','2026-12-26T03:04:02+08:00','time'),
                         ('spurious',1,'schema')]:
        expect('wrong_'+field+'_'+type(value).__name__,tag,{**files,'meta.json':encode({**meta,field:value})})
    for n,tag in [('stdout.txt','output'),('stderr.txt','error'),('request.txt','script')]:
        expect('wrong_'+n,tag,{**files,n:files[n]+b'x'})
    expect('outer_exit','wrapper',p=(1,proc[1],b''))
    expect('outer_stderr','wrapper',p=(0,proc[1],b'x'))
    expect('extra_output','trailer',p=(0,b'x'+proc[1],b''))
    expect('wrong_trailer','trailer',p=(0,proc[1].replace(b'rc=0',b'rc=1'),b''))
    expect('duplicate_trailer','trailer',p=(0,proc[1]*2,b''))
    expect('truncated_box','trailer',p=(0,proc[1].replace(b'a'*768,b'a'*767),b''))
    events=[]
    active=[True]
    def get():
        events.append('pipe')
        return bytearray(s.r.extract(s.fixture(),s.sha(s.fixture())))
    def paint(line):events.append('render' if line else 'clear')
    def make():
        events.clear()
        screen=v.Screen(lambda:active[0],events.append,get,paint)
        screen.ready()
        return screen
    screen=make()
    screen.mask(b'MASK\n')
    ck('masked',events,[b'READY',b'MASKED'])
    screen.close()
    ck('unseen_close',events,[b'READY',b'MASKED','clear',b'CLOSED'])
    def refused(k,f):
        try:f()
        except ValueError:bad=True
        else:bad=False
        ck(k,bad,True)
    refused('closed',screen.click)
    screen=make()
    refused('early',screen.click)
    screen.mask(b'MASK\n')
    active[0]=False
    refused('lost_desktop',screen.click)
    ck('lost_unread','pipe' in events,False)
    active[0]=True
    screen=make()
    screen.mask(b'MASK\n')
    screen.click()
    refused('second_click',screen.click)
    screen.close()
    ck('display_order',events,[b'READY',b'MASKED',b'REVEAL','pipe','render',b'DRAWN','clear',b'CLOSED'])
    print('PASS fixture; audit and masked-viewer logic; no live operation')
if __name__=='__main__':
    if sys.argv[1:]==['--audit']:check()
    elif sys.argv[1:]==['--box']:box()
    elif sys.argv[1:]==['--mask']:viewer()
    else:sys.exit(3)
