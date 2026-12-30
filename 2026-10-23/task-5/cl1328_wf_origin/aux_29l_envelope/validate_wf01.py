"""PC only. One new combination. No real paths reached by worker or receiver."""
import ast,hashlib,json,os,posixpath,stat,struct,sys,subprocess
from pathlib import Path
from types import SimpleNamespace as NS
for env_name in ('OMP_NUM_THREADS','OPENBLAS_NUM_THREADS','MKL_NUM_THREADS'):
    os.environ[env_name]='1'
import numpy as np
D=Path(__file__).resolve().parent
T=D.parents[1]
FILES=[
 [
  "cl1328_wf_origin/aux_29l_envelope/request_wf01.sh",
  "0954f63a71109606cac19098c8b3f9c20b3fc0281039da54946d1c5c737f6542"
 ],
 [
  "cl1328_wf_origin/aux_29l_envelope/receive_wf01.py",
  "0b50904791d66ce759b35b7c12ab544ca7e9540582e1168fab328678636e99f8"
 ],
 [
  "cl1328_wf_origin/aux_29l_envelope/records/worker_sources.tsv",
  "75ce3af3e50ce12c453a7598fb3bc34a176022985a29ed1999404ac986e8333a"
 ],
 [
  "cl1329_keyan11/aux_29l_site/request_nd_v2.sh",
  "5b86eeabe19f6351034086ee6e213b78485c9d42d2dadefd8bd780d35750bee5"
 ],
 [
  "cl1329_keyan11/four_tables_28g/job_g_wf.py",
  "7f1d2eb7a4dd5aad70de5739ae3b68f6d1e2d9ef2fcd4dce2b12a07ca7fbc97c"
 ],
 [
  "cl1328_wf_origin/aux_29l/site_only/e_fmt/verify_pair_l.py",
  "46d36011dacd079181027faa7e92bd4a6c2464e2c3e933a59608ea99d8e5eef1"
 ]
]
WORKER='d4f1893ac4251895e1a7081a742e1051237865f9edf93329fbb6faf0f70936ef'
ORDER='AUX29L-WF01'
N=5858
checks=0

def check(name,want,got):
    global checks
    print(name,'expected',want,'observed',got,'MATCH' if want==got else 'HOLD',file=o,flush=True)
    if want!=got:raise SystemExit(2)
    checks+=1

def no(name,why,fn):
    got=None
    try:fn()
    except (ValueError,PermissionError) as exc:got=str(exc)
    check(name,why,got)

def sha(b):return hashlib.sha256(b).hexdigest()
def load(row):
    p,h=row
    b=(T/p).read_bytes()
    check(p,h,sha(b))
    return b

def expect(test,reason):
    if not test:raise ValueError(reason)


def envelope(req, prior, manifest, g):
    head,r=req.split(b"<<'END_29L_WF'\n")
    body,tail=r.split(b'END_29L_WF\n')
    before,rest=prior.split(b"<<'END_29L_ND'\n")
    old,after=rest.split(b'END_29L_ND\n')
    expect(head==before.replace(b'AUX29L-ND01',b'AUX29L-WF01'),'head')
    expect(tail==after.replace(b'AUX29L-ND01',b'AUX29L-WF01').replace(
        sha(old).encode(),WORKER.encode()),'limits')
    first,loc,code=body.split(b'\n',2)
    modules=ast.literal_eval(first[8:].decode())
    expect([(k+'.py',sha(v),h) for k,v,h in modules]==manifest,'modules')
    locs=ast.literal_eval(loc.split(b'=',1)[1].decode())
    env={k.targets[0].id:ast.literal_eval(k.value) for k in ast.parse(g).body
         if isinstance(k,ast.Assign) and isinstance(k.targets[0],ast.Name)
         and k.targets[0].id in ('ROOT','WF_ROOT')}
    nd=ast.literal_eval(old.split(b'\n',2)[1].split(b'=',1)[1].decode())[2]
    expect(locs==(env['WF_ROOT'],env['ROOT'],nd,posixpath.join(posixpath.dirname(nd),ORDER)),'locations')
    expect(sha(body)==WORKER,'worker')
    return body


def inspect(req, prior, table, g):
    manifest=[(Path(p).name,h,h) for p,h in (v.split('\t') for v in table.decode().splitlines())]
    check('module count',14,len(manifest))
    body=envelope(req,prior,manifest,g)
    out=subprocess.run([r'C:\Program Files\Git\bin\bash.exe','--noprofile','--norc','-n','-s'],
                       input=req,stdout=subprocess.PIPE,stderr=subprocess.PIPE,
                       env={k:os.environ[k] for k in ('SystemRoot','PATH','TEMP','TMP') if k in os.environ},timeout=25)
    check('Bash syntax only',(0,0,0),(out.returncode,len(out.stdout),len(out.stderr)))
    for label,old,new,why in [('module byte',b'AUX29L-WF01',b'AUX29L-WF09','modules'),
                              ('axis source',b'AUX29L-ND01',b'AUX29L-ND09','locations')]:
        if label=='module byte':
            top,other=body.split(b'\n',1)
            edit=top.replace(old,new,1)+b'\n'+other
        else:
            top,loc,other=body.split(b'\n',2)
            edit=top+b'\n'+loc.replace(old,new,1)+b'\n'+other
        no(label,why,lambda:envelope(req.replace(body,edit,1),prior,manifest,g))
    no('timeout change','limits',lambda:envelope(req.replace(b'timeout 3600s',b'timeout 3500s'),
                                                 prior,manifest,g))
    d={'__name__':'pc_worker'}
    exec(compile(body,'worker.py','exec'),d)
    worker,members=d['load']()
    check('load once',('site_wf01',9,ORDER),(worker.__name__,len(members),worker.ORDER))
    return worker,members


def receipt(rc,req):
    space={'__file__':str(D/'receive_wf01.py'),'__name__':'pc_receiver'}
    exec(compile(rc,'receive_wf01.py','exec'),space)
    accept=space['accept']
    check('receiver pin',sha(req),space['PIN'])
    line=b'AUX29L-WF01 STORED\n'
    terminal=line+b'\n[ssh_log] #7654321 host=10.4.42.241 rc=0\n'
    meta=dict(n=7654321,host='10.4.42.241',rc=0,start='2001-01-01T00:00:00+08:00',
              end='2001-01-01T00:00:03+08:00',request_sha256=sha(req),
              stdout_sha256=sha(line),stderr_sha256=sha(b''))
    def call(change):
        hit=[]
        def read(n,k):
            expect(n==7654321 and k not in hit,'log scope')
            hit.append(k)
            x=dict(meta)
            if change=='meta':x['rc']=1
            if change=='digest':x['request_sha256']='0'*64
            if change=='clock':x['end']='2000-01-01T00:00:03+08:00'
            return {'request.txt':req+b'X' if change=='copy' else req,
                    'stdout.txt':line+b'X' if change=='stdout' else line,
                    'stderr.txt':b'X' if change=='stderr' else b'',
                    'meta.json':json.dumps(x).encode()}[k]
        proc=NS(returncode=int(change=='rc'),stdout=terminal+(b'X' if change=='line' else b''),
                stderr=b'X' if change=='wrapper' else b'')
        x=accept(proc,req+b'X' if change=='request' else req,read)
        return x,hit
    x,hit=call(None)
    check('admin only',(ORDER,0,'STORED',True),(x['order'],x['rc'],x['state'],
          set(x)==set('order n start end host rc request state'.split())))
    check('only four files',['request.txt','stdout.txt','stderr.txt','meta.json'],hit)
    for k,v in [('rc','wrapper'),('wrapper','wrapper'),('line','terminal'),('request','request'),
                ('copy','audit request'),('stdout','streams'),('stderr','streams'),
                ('meta','identity'),('digest','digest'),('clock','time')]:
        no('receipt '+k,v,lambda:call(k))


def stub(src):
    # Use only the frozen fixture constructor, not the tests, modules or original worker.
    chosen=[n for n in ast.parse(src).body if
            (isinstance(n,ast.FunctionDef) and n.name in ('wire','menu','fixture','new_header','changed'))
            or (isinstance(n,ast.Assign) and isinstance(n.targets[0],ast.Name)
                and n.targets[0].id in ('N','KEYS','LENGTHS'))]
    d=dict(np=np,struct=struct,json=json,check=check)
    exec(compile(ast.Module(body=chosen,type_ignores=[]),'artificial','exec'),d)
    return d


def commitment():
    # Separate incremental reference, without using any site matrix.
    g=np.random.Generator(np.random.PCG64(20261115))
    h=hashlib.sha256()
    for j in range(200):
        m=g.integers(0,N,size=(100,N))
        h.update(memoryview(m.astype('<i8',copy=False)).cast('B'))
        if j==19:prefix=h.hexdigest()
    return h.hexdigest(),prefix


class Mem:
    """Virtual files and guard callback only. Never access OS descriptors."""
    O_WRONLY,O_RDWR,O_CREAT,O_TRUNC,O_APPEND=1,2,4,8,16
    O_EXCL,O_RDONLY,O_NONBLOCK,O_NOFOLLOW,O_CLOEXEC,O_DIRECTORY=32,0,64,128,256,512
    path=NS(realpath=posixpath.normpath,abspath=posixpath.normpath,join=posixpath.join)
    cwd='/mock/job'
    def __init__(self):
        self.data={}
        self.ops=[]
        self.syncs=[]
        self.hook=None
        self.bad=False
    def fsdecode(self,p):return p
    def getcwd(self):return self.cwd
    def getuid(self):return 101
    def stat(self,p,**kw):
        folder=p==self.cwd
        return NS(st_dev=111,st_ino=1 if folder else list(self.data).index(p)+2,
                  st_mode=stat.S_IFDIR|0o700 if folder else stat.S_IFREG|0o600,
                  st_size=0 if folder else len(self.data[p]),st_mtime_ns=22,st_ctime_ns=23,
                  st_uid=101,st_nlink=1)
    def fstat(self,p):return self.stat(p)
    def open(self,p,flags,mode=None):
        if flags&self.O_DIRECTORY:
            expect(p==self.cwd,'folder')
            return p
        if self.hook:self.hook('open',(p,None,flags))
        write=bool(flags&self.O_WRONLY)
        expect(flags&self.O_NOFOLLOW and flags&self.O_CLOEXEC,'flags')
        if write:
            expect(mode==0o600 and flags&self.O_EXCL and flags&self.O_CREAT and
                   p not in self.data,'exclusive')
            self.data[p]=b''
        else:expect(p in self.data,'named')
        self.ops.append((p,write))
        return p
    def close(self,p):expect(p==self.cwd,'close')
    def fsync(self,p):self.syncs.append(p)
    def fdopen(self,p,mode):
        sys0=self
        class F:
            def __enter__(self):return self
            def __exit__(self,*args):return False
            def fileno(self):return p
            def flush(self):pass
            def read(self):
                expect(mode=='rb','read mode')
                return sys0.data[p]+(b'X' if sys0.bad else b'')
            def write(self,b):
                expect(mode=='wb','write mode')
                sys0.data[p]=b
                return len(b)
        return F()
    def install(self,fn):
        expect(self.hook is None,'single hook')
        self.hook=fn


def trial(w,members,src):
    mock=Mem()
    w.os=mock
    w.sys=NS(prefix='/mock/lib',base_prefix='/mock/lib',version_info=(3,9),addaudithook=mock.install)
    ds=stub(src)
    keys=ds['KEYS'][::-1]
    ref=sha(json.dumps(keys,separators=(',',':')).encode()+b'\n')
    pos={k:i for i,k in enumerate(sorted(keys))}
    axis=dict(scheme='nd-key-rank-v1',ordered_sha=ref,rank=[pos[k] for k in keys])
    full,prefix=commitment()
    raw=ds['fixture']()
    draw=ds['wire'](('unused','other',full,prefix))[8:]
    raw=ds['new_header'](raw,ds['wire'](('draw',))[8:],draw)
    roots=('/mock/w','/mock/p','/mock/a',mock.cwd)
    loc=w.Local(*roots)
    paths=loc.paths
    check('named only',True,set(paths)=={'axis','prior','20261006wf','20261007wf','20261008wf'})
    pins={}
    for seed,k in zip(w.SEEDS,w.WF):
        value=ds['changed'](raw,b'20261006',seed.encode())
        mock.data[paths[k]]=value
        pins[k]=[len(value),sha(value),w.marker(mock.stat(paths[k]))]
    # Distinct unused JSON values: never even load their names.
    trash={'unused':[['trick },]"\\',{'k':0}]]}
    mock.data[paths['prior']]=w.encode({'inputs':dict(pins,**trash),**trash})
    mock.data[paths['axis']]=w.encode({'axis':axis,**trash})
    leaf=[]
    def only(b):
        expect(b'unused' not in b and b'trick' not in b,'unrequested')
        leaf.append(True)
        return json.loads(b)
    w.json=NS(loads=only,dumps=json.dumps)
    check('integrated worker','STORED',w.execute(*roots,members))
    check('approved controls only',6,len(leaf))
    summary,receipt=[mock.cwd+'/'+k+'.json' for k in ('summary','receipt')]
    calls=[(paths[k],False) for k in ('prior','axis',*w.WF)]
    calls+=[(p,a) for p in (summary,receipt) for a in (True,False)]
    check('5 reads plus 2 creates with readback',True,mock.ops==calls)
    check('both sync and directory',True,mock.syncs==[summary,receipt,mock.cwd])
    check('domain delivery',True,set(mock.data)==set(paths.values())|{summary,receipt})
    r=json.loads(mock.data[receipt])
    check('receipt scope',True,set(r)==set(
        'order inputs controls axis_checked draw_checked gates_checked projection output code readback'.split()))
    check('receipt properties',True,r['order']==ORDER and r['inputs']==3 and r['controls']==2 and
          r['projection']==1 and all(r[k] is True for k in
          ('axis_checked','draw_checked','gates_checked','readback')) and
          r['output']==[len(mock.data[summary]),sha(mock.data[summary])] and
          r['code']=={k:sha(v) for k,v in members.items()})
    check('no synthetic identifier in output',False,b'fixture-' in mock.data[summary]+mock.data[receipt])
    result=json.loads(mock.data[summary])
    check('outputs',True,set(result)=={'A25','A27',w.E.TAG})
    check('whole and layers',(N,11712/5858,[3904,75,1878]),(result['A25']['n'],
          result['A25']['S-k']['point'],[d['n'] for d in result['A27']['layers']]))
    z=result[w.E.TAG]
    check('paired draws and H',(.5,0,[.5,.5]),(z['point'],z['invalid_draws'],z['A95']))
    no('extra path','file',lambda:mock.hook('open',('/mock/other',None,0)))
    no('enumerate','operation',lambda:mock.hook('os.listdir',('/mock',)))
    no('reopen','one',lambda:mock.hook.__self__.get('prior'))
    no('extra write','save-once',lambda:mock.hook.__self__.save('third',b'x'))
    no('missing input','incomplete',lambda:w.original(w.encode({'inputs':dict(list(pins.items())[1:])})))
    no('axis extra','axis-extra',lambda:w.control(w.encode({'axis':dict(axis,x=0)})))
    no('axis change','axis-hash',lambda:w.axis_nd.restore(keys,dict(axis,ordered_sha='0'*64)))
    no('axis permutation','permutation',lambda:w.axis_nd.restore(keys,dict(axis,rank=[0]*N)))
    no('full mismatch','draw-pair',lambda:w.packet(raw,w.SEEDS[0],'bad',prefix))
    no('prefix mismatch','draw-pair',lambda:w.packet(raw,w.SEEDS[0],full,'bad'))
    no('not passed','gate',lambda:w.packet(
       ds['changed'](raw,b'"pass",true',b'"pass",null'),w.SEEDS[0],full,prefix))
    fresh=Mem()
    w.os=fresh
    probe=w.Local(*roots)
    name=w.WF[0]
    fresh.data[paths[name]]=mock.data[paths[name]]
    size,digest,m=pins[name]
    no('marker','input-marker',lambda:probe.get(name,[size,digest,m[:-1]+[24]]))
    fresh.bad=True
    no('output fault','readback',lambda:probe.save('summary',b'control'))
    check('no commit after fault',False,receipt in fresh.data)


def main():
    req,rc,table,prior,g,src=map(load,FILES)
    w,members=inspect(req,prior,table,g)
    receipt(rc,req)
    trial(w,members,src)
    for row in FILES:load(row)
    print('MATCHES',checks,'PASS',file=o)
    print('PC package and virtual WF-only cell',checks,'PASS')


if __name__=='__main__':
    with (D/'records/validate_wf01.txt').open('x',encoding='utf-8',newline='\n') as o:
        main()
