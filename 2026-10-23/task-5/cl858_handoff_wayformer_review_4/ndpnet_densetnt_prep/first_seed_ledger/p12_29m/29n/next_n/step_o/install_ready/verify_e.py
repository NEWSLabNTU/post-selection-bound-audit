"""Check the transmitted text against independent software bytes. No network calls."""
import sys,ast,json,io,zipfile,hashlib,zlib,datetime,contextlib,subprocess
from pathlib import Path
from types import SimpleNamespace as NS
D=Path(__file__).resolve().parent
P=D.parent/'preflight'
T=D.parents[7]
sys.path.insert(0,str(D))
import compose as make,contact as c
def eq(n,x,y):
    print(n,'observed',x,'expected',y,flush=True)
    if x!=y:raise AssertionError(n)
def refuse(n,fn,value):
    try:fn()
    except ValueError as e:eq(n,str(e),value)
    else:eq(n,'accepted',value)
raw=make.render()
eq('request pin',hashlib.sha256(raw).hexdigest(),c.R)
eq('length',len(raw),255497)
lines=raw.splitlines(keepends=True)
eq('shell first',lines[0].startswith(b'nvidia-smi --help '),True)
eq('shell core',b'ulimit -c 0\n' in lines,True)
eq('shell stdin',lines[6].endswith(b" -IBS - <<'ND_INSTALL_ONLY_29O'\n"),True)
eq('heredoc unique',lines.count(b'ND_INSTALL_ONLY_29O\n'),1)
eq('trailer',lines[-2:]==[b'raise SystemExit(main())\n',b'ND_INSTALL_ONLY_29O\n'],True)
src=b''.join(lines[7:-2])
eq('installer',src.startswith((P/'software.py').read_bytes()+(D/'remote.py.in').read_bytes()),True)
ns={}
exec(compile(src,'inert-request','exec'),ns)
z,b=[zlib.decompress(bytes.fromhex(ns[s])) for s in ('ZIP_HEX','BILL_HEX')]
eq('zip exact',z==(P/'software.zip').read_bytes(),True)
eq('bill exact',b==(P/'SOFTWARE.tsv').read_bytes(),True)
expected={'t5/'+row[2]:row[3] for row in (s.split('\t') for s in b.decode().splitlines()) if row[0]=='software'}
with zipfile.ZipFile(io.BytesIO(z)) as f:
    eq('archive count',len(f.infolist()),55)
    files={n:f.read(n) for n in f.namelist()}
eq('bill mapping',{k:c.h(v) for k,v in files.items()}==expected,True)
env=dict.fromkeys(ns['THREADS'],'1')
env.update(CUDA_VISIBLE_DEVICES='',NVIDIA_VISIBLE_DEVICES='void',CUDA_CACHE_DISABLE='1',XDG_CACHE_HOME='/dev/null')
params=['newslab-server-241',1000090,1000090,'thsxw','/home/thsxw',ns['PY'],'cpython',(3,10,22),(1,1,1),(0,0),env,1]
from pathlib import PurePosixPath
ns['HOME']=PurePosixPath(ns['HOME'].as_posix())
eq('site fixture',ns['guard'](*params),None)
for i,val,why in [(0,'wrong','site'),(1,0,'account'),(7,(3,9,2),'python'),(9,(1,1),'core'),
                  (10,dict(env,CUDA_VISIBLE_DEVICES='1'),'devices'),(11,0,'threads')]:
    q=params.copy()
    q[i]=val
    refuse('bad '+why,lambda:ns['guard'](*q),why)
eq('parent',ns['parent_ok'](1,0o700,True,True,1),None)
refuse('parent mode',lambda:ns['parent_ok'](1,0o720,True,True,1),'parent')
refuse('parent link',lambda:ns['parent_ok'](1,0o700,True,False,1),'parent')
eq('limits',ns['capacity'](10,10,10,10,10,8,10),None)
for i in (0,1,4,5):
    args=[10,10,10,10,10,8,10]
    args[i]-=1
    refuse('limit '+str(i),lambda:ns['capacity'](*args),'space' if i<2 else 'limits')
dirs=ns['targets'](files)
refuse('unexpected entry',lambda:ns['certify'](files,dirs,set(files)|dirs|{'extra'},files.get),'tree')
refuse('changed member',lambda:ns['certify'](files,dirs,set(files)|dirs,lambda n:files[n]+b'x'),'readback')
caps=[99999999,10000,2000000]
ns.update(precheck=lambda fs,ds:caps,root_id=lambda p:[2,9],
          final_check=lambda fs,ds:(ns['certify'](fs,ds,set(files)|dirs,files.get),[2,9]),
          install=lambda blob,bill,pin:len(files) if (blob,bill,pin)==(z,b,c.Z) else 0)
stream=io.StringIO()
with contextlib.redirect_stdout(stream):rc=ns['main']()
eq('synthetic remote exit',rc,0)
report=json.loads(stream.getvalue())
eq('independent report',{k:report[k] for k in c.expect()},c.expect())
# Same source, same guard, no subprocess creation. Memory-only files and a capture stub.
wp=T/'cl131_post_seed2_tools/phase_b/ssh_log.py'
wrapper=wp.read_bytes()
eq('C3895',c.h(wrapper),c.W)
space={'__file__':str(wp),'__name__':'check_only'}
exec(compile(wrapper,'C3895','exec'),space)
data={}
class Mem:
    def __init__(self,n):self.n=n
    def __truediv__(self,n):return Mem(n)
    def mkdir(self,**kw):pass
    def iterdir(self):return iter(())
    def read_bytes(self):
        if self.n!='request.sh':raise AssertionError('source')
        return raw
    def write_text(self,v,encoding):data[self.n]=v.replace('\n','\r\n').encode(encoding)
    def write_bytes(self,v):data[self.n]=v
@contextlib.contextmanager
def append(path,mode,encoding):
    if (path.n,mode)!=('index.jsonl','a'):raise AssertionError('index')
    buf=io.StringIO()
    yield buf
    path.write_text(buf.getvalue(),encoding)
seen=[]
def capture(argv,**kw):
    seen.append((argv,kw))
    return NS(stdout=stream.getvalue().replace('\r\n','\n').encode(),stderr=b'',returncode=0)
space.update(LOG=Mem('instance'),pathlib=NS(Path=Mem),open=append,
             subprocess=NS(run=capture,TimeoutExpired=subprocess.TimeoutExpired))
saved=sys.argv
try:
    sys.argv=['ssh_log.py',c.HOST,'--script','request.sh','--timeout','180']
    with contextlib.redirect_stdout(io.StringIO()),contextlib.redirect_stderr(io.StringIO()):
        status=space['main']()
finally:sys.argv=saved
eq('C3895 exit',status,0)
eq('transport calls',len(seen),1)
argv,kw=seen[0]
eq('host and method',argv[-2:],['thsxw@10.4.42.241','bash --noprofile --norc -s'])
eq('strict','StrictHostKeyChecking=yes' in argv and 'BatchMode=yes' in argv,True)
eq('wire bytes',kw['input']==raw and kw['stdin'] is None and kw['timeout']==180 and kw['capture_output'],True)
def post(parts=data,req=raw,index=c.BIND,code=status):
    return c.post(parts,req,wrapper,index,code)
eq('complete post',post(),True)
refuse('wrapper failure',lambda:post(code=1),'wrapper-exit')
refuse('changed request',lambda:post(req=raw[:-1]+b'x'),'request')
refuse('wrong attempt',lambda:post(index=c.BIND[:2]+('other',)+c.BIND[3:]),'binding')
refuse('missing stream',lambda:post({k:v for k,v in data.items() if k!='stderr.txt'}),'streams')
for val in (1,'timeout'):
    m=dict(json.loads(data['meta.json']),rc=val)
    d={**data,'meta.json':json.dumps(m).encode(),'index.jsonl':json.dumps(m).encode()+b'\n'}
    refuse('remote '+str(val),lambda:post(d),'remote-exit')
print('RESULT: PASS')
