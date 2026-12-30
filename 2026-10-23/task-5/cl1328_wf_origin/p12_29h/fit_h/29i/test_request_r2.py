"""Compile just the administrative body. All filesystem operations below are virtual."""
from pathlib import Path
from types import SimpleNamespace as NS
import io, contextlib, hashlib, ast, json, stat

D=Path(__file__).resolve().parent
def sha(b):return hashlib.sha256(b).hexdigest()
def ck(name,want,got):
    print(name,'expected',want,'observed',got,'MATCH' if want==got else 'HOLD',file=o,flush=True)
    if want!=got:raise SystemExit(2)

class FS:
    O_PATH=1
    O_DIRECTORY=2
    O_NOFOLLOW=4
    O_CLOEXEC=8
    O_RDONLY=0
    O_NONBLOCK=16
    environ={'CUDA_VISIBLE_DEVICES':''}
    def __init__(self,case):
        self.at={}
        self.i=0
        self.opens=[]
        self.examined=[]
        self.case=case
        self.tree={'/app/wfledger/'+name+'.py':name.encode() for name in ('storage','history','adapter','ledger')}
        self.files={k[5:]:sha(b) for k,b in self.tree.items()}
        self.files['F.json']=sha(b'config')
        self.tree['/app/FILES.json']=json.dumps(self.files).encode()
        self.state={k:'/test/'+k for k in ('stage','excluded','F','cache','06_HEADER','06_INDEX',
                                           '07_HEADER','07_INDEX','08_HEADER','08_INDEX')}
        self.route=dict(fixed=self.state,app='/app',manifest_pin=sha(self.tree['/app/FILES.json']),
                    config_pin=sha(b'config'),code={k:sha(k.encode()) for k in ('adapter','history','ledger','storage')})
        if case=='ledger':self.tree['/app/wfledger/ledger.py']=b'other'
        if case=='manifest':self.tree['/app/FILES.json']+=b' '
        if case=='config':self.route['config_pin']=sha(b'other')
    def getuid(self):return 81
    def geteuid(self):return 81
    def open(self,p,flags,dir_fd=None):
        assert flags&4 and flags&8
        full=self.at[dir_fd]+'/'+p if dir_fd else ''
        self.i+=1
        self.at[self.i]=full
        if not flags&1:
            self.opens.append(full)
            assert full in self.tree
        return self.i
    def close(self,k):del self.at[k]
    def stat(self,p,dir_fd,follow_symlinks):
        assert not follow_symlinks
        full=self.at[dir_fd]+'/'+p
        self.examined.append(full)
        if self.case=='missing' and full=='/test/excluded':raise FileNotFoundError
        return self.st(full)
    def st(self,full):
        link=self.case=='link' and full=='/test/F'
        return NS(st_size=len(self.tree.get(full,b'.')),st_mode=stat.S_IFLNK if link else stat.S_IFREG,
                  st_dev=1,st_ino=1,st_mtime_ns=2,st_ctime_ns=3)
    def fstat(self,k):
        s=self.st(self.at[k])
        if self.case=='changed' and self.at[k]=='/app/FILES.json':s.st_ino+=1
        return s
    def fdopen(self,k,mode):
        assert mode=='rb'
        own=self
        class Buffer(io.BytesIO):
            def fileno(self):return k
            def __exit__(self,*args):
                own.close(k)
                return super().__exit__(*args)
        return Buffer(self.tree[self.at[k]])

def run():
    b=(D/'preflight_241.sh').read_bytes()
    ck('candidate','5ecd02e156d8ea3c55da5e15c7ea1365c550c3c97e5ab4dc35bb79178cf65a09',sha(b))
    a=b.decode('ascii').splitlines()
    ck('header',["nvidia-smi --help >/dev/null 2>&1 || exit 40","set -eu","ulimit -c 0",
       "export CUDA_VISIBLE_DEVICES=''","exec /usr/bin/python3 -IBS - <<'WF_P12_29I'"],a[:5])
    ck('trailer','WF_P12_29I',a[-1])
    t=ast.parse('\n'.join(a[5:-1]))
    ck('imports',['hashlib','json','os','pwd','resource','socket','stat','sys'],[n.name for n in t.body[0].names])
    live=ast.literal_eval(t.body[1].value)
    ck('canonical metadata leaves',sorted(['windows.jsonl','EXCLUDED_INPUT_WINDOWS.jsonl','F.json']+
       ['INDEX.json']*4+['HEADER.json']*3),sorted(p.split('/')[-1] for p in live['fixed'].values()))
    ck('fixed source names',['adapter','history','ledger','storage'],sorted(live['code']))
    ck('definition only',True,all(type(x) is ast.FunctionDef for x in t.body[2:-1]))
    code=compile(ast.Module(body=t.body[2:-1],type_ignores=[]),'<in-memory-requests>','exec')
    for case,rc,stop in [('ok',0,None),('missing',43,'excluded'),('link',43,'F'),('changed',43,'source_manifest'),
          ('manifest',43,'source_manifest'),('config',43,'source_manifest'),('ledger',43,'ledger'),('host',41,'identity')]:
        fs=FS(case)
        ctx=dict(os=fs,pwd=NS(getpwuid=lambda uid:NS(pw_name='thsxw')),ROUTE=fs.route,hashlib=hashlib,json=json,
                 socket=NS(gethostname=lambda:'other' if case=='host' else 'newslab-server-241'),stat=stat,
                 resource=NS(RLIMIT_CORE=1,getrlimit=lambda _: (0,0)),
                 sys=NS(dont_write_bytecode=True,flags=NS(isolated=True,dont_write_bytecode=True,no_site=True,optimize=0)))
        exec(code,ctx)
        buf=io.StringIO()
        with contextlib.redirect_stdout(buf):got=ctx['main']()
        ck(case+' rc',rc,got)
        ck(case+' closed',0,len(fs.at))
        ck(case+' nonsoftware opened',[],[s for s in fs.opens if s not in fs.tree])
        ck(case+' single output',1,len(buf.getvalue().splitlines()))
        token,raw=buf.getvalue().split(' ',1)
        ck(case+' token','WF_P12_PREREQ',token)
        reply=json.loads(raw)
        facts=reply.pop('facts')
        ck(case+' controls',dict(code=rc,data_opened=False,input_digests_checked=False,read_authorized=False),reply)
        ck(case+' membership',True,set(facts)<=set(fs.state)|{'source_manifest','identity'}|set(fs.route['code']))
        if case=='ok':
            ck('positive originals',sorted(fs.state.values()),sorted(p for p in fs.examined if p not in fs.tree))
            ck('software once',sorted(fs.tree),sorted(fs.opens))
            ck('role states',['MATCH']*5+['REGULAR']*10,sorted(facts.values()))
        else:
            ck(case+' hold','ABSENT' if case=='missing' else 'HOLD',facts[stop])
        if case=='host':ck('wrong host opens nothing',[],fs.examined)
    print('RESULT: PASS',file=o)
if __name__=='__main__':
    with (D/'records/request_r2.txt').open('x',encoding='utf8',newline='\n') as o:run()
