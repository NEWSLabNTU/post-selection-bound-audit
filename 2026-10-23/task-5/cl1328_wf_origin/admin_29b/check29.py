"""PC only. No execution of the request, wrapper, shell, or real POSIX operations.
Load just the request's pure declarations and functions over isolated mock objects.
"""
import ast, hashlib, json, re, stat, traceback
from contextlib import ExitStack
from pathlib import Path
from types import SimpleNamespace as NS

D=Path(__file__).resolve().parent
T=D.parents[1]
pinned={"parent29c.sh":"7ab88b694fe5e291a1702e4784b946b19b377b908b8c1859b4e1b29ed32c0f96","review29c.py":"df0670e9a1d3f47cedfad9fc42e26f33fcfb4e6918c10eec5d856eab99927ec8","parent29b.sh":"75a34b18fcdec46fe1e88c326143e6616d2a790284f3a6949825acd71e3b2a49","review29.py":"b1f0cedac8c38c7454c9c433bb9e71bf20fd8699e8a160b19120044e091c0a78","records/reference.txt":"1eddb8818db110800058061873a3dbcd263b0d4ed05fd215918f6008da7df393"}
public={"20":["cl1328_wf_origin/evidence_link_pc_1228/once28/admin_once.sh","600d584fde48b2378b70ff16a5f892e81bebf3a963129b0ad21a7376866f3622"],"21":["cl1328_wf_origin/evidence_link_pc_1228/once28/pc_receipt.py","0cf4a85196fafa0435d27a66555fb334903d9c78400192fc679fab6b017c8728"],"29":["cl131_post_seed2_tools/phase_b/ssh_log.py","a921bbcccfaa8e6647291d72f8651666ff7786c9a075389d73f832d0a3abe3a2"]}

def check(name,want,got):
    print(name,'expected',repr(want),'observed',repr(got),'MATCH' if want==got else 'HOLD',file=out,flush=True)
    if want!=got:raise SystemExit(2)
def sha(b):
    return hashlib.sha256(b).hexdigest()
def verified(f,h):
    data=f.read_bytes()
    check('source '+f.name,True,h==sha(data))
    return data
def typed(x):
    return (json.dumps(x,sort_keys=True,separators=(',',':'),allow_nan=False)+'\n').encode()
def reference(toy):
    return sha(b'WF29B-code-reference\x00'+hashlib.sha256(toy).digest())

class Memory:
    O_RDONLY=0
    O_CLOEXEC=1
    O_DIRECTORY=2
    O_NOFOLLOW=4
    O_NONBLOCK=8
    def __init__(self,toy,fault):
        self.toy=toy
        self.fault=fault
        self.contents=[]
        self.visits=[]
        self.live={}
        self.tree={(None,'/home/thsxw'):1,(1,'WF_CPU_CL1328'):2,(2,'state'):3,
                   (1,'WF-MAIN-CL1313-a01'):4,(1,'WF-MAIN-CL1313-a01.server23'):5,
                   (3,'CPU.parent27'):6}
        self.path=NS(realpath=lambda x:x)
        self.environ={'CUDA_VISIBLE_DEVICES':''}
    def getuid(self):return 1000090
    def geteuid(self):return 1000090
    def info(self,i):
        mode=stat.S_IFREG|0o600 if i==6 else stat.S_IFDIR|0o700
        if i==6 and self.fault=='link': mode=stat.S_IFLNK|0o600
        if i==6 and self.fault=='readable':mode=stat.S_IFREG|0o644
        ino=99 if i==6 and self.fault=='replaced' and self.contents else i
        return NS(st_dev=1,st_ino=ino,st_size=len(self.toy) if i==6 else 0,st_mode=mode,
                  st_uid=5 if i==6 and self.fault=='owner' else 1000090,st_nlink=2 if i==6 and self.fault=='hard' else 1,
                  st_mtime_ns=4,st_ctime_ns=5)
    def stat(self,name,*,dir_fd,follow_symlinks):
        if follow_symlinks is not False:raise AssertionError()
        if name in ('CPU.HOLD','HOLD.json'):
            self.visits.append(dir_fd)
            if self.fault=='stop'+str(dir_fd):return self.info(7)
            raise FileNotFoundError()
        i=self.tree[dir_fd,name]
        if i==6 and self.fault=='absent':raise FileNotFoundError()
        return self.info(i)
    def open(self,name,flags,*,dir_fd):
        i=self.tree[dir_fd,name]
        if flags!=(13 if i==6 else 7) or i in self.live:raise AssertionError()
        self.live[i]=name
        return i
    def fstat(self,fd):
        if fd not in self.live:raise AssertionError()
        return self.info(fd)
    def close(self,fd):self.live.pop(fd)
    def read(self,fd,n):
        if fd!=6 or n!=245 or self.contents:raise AssertionError()
        self.contents.append(self.live[fd])
        return self.toy

def trial(g,toy,ref,fault=''):
    mem=Memory(toy,fault)
    g.update(os=mem,sys=NS(flags=NS(isolated=1,no_site=1,optimize=0),dont_write_bytecode=True,argv=['-']),
             socket=NS(gethostname=lambda:'toy' if fault=='host' else 'newslab-server-241'),EXPECT=ref)
    try:
        result=g['inspect']()
    except ValueError:
        result=None
    if mem.live:raise AssertionError()
    return result,mem.contents,mem.visits

def run():
    src={k:verified(T/path,h) for k,(path,h) in public.items()}
    body={k:verified(D/k,h) for k,h in pinned.items()}
    q=body['parent29c.sh']
    reviewer=body['review29c.py']
    check('delta first line only',True,q==body['parent29b.sh'].replace(b' 2>&1 ||',b' ||',1))
    check('delta request pin only',True,reviewer==body['review29.py'].replace(sha(body['parent29b.sh']).encode(),sha(q).encode()))
    head=src['20'].splitlines()[:6]
    check('original six line shell with distinct delimiter',head,[v.replace(b'PARENT29',b'WF28_ONLY') for v in q.splitlines()[:6]])
    check('unique final delimiter',True,q.endswith(b'\nPARENT29\n') and q.count(b'\nPARENT29\n')==1)
    check('UTF-8 LF only',True,b'\r' not in q and q.decode('utf8').encode('utf8')==q)
    wrapper=ast.parse(src['29'])
    def constants(name):
        return next(n.value for n in wrapper.body if isinstance(n,ast.Assign) and getattr(n.targets[0],'id',None)==name)
    check('wrapper admits only intended target in request',True,'10.4.42.241' in ast.literal_eval(constants('HOSTS')))
    for k in ('DENY','RM'):
        check('unchanged wrapper '+k,False,bool(re.search(ast.literal_eval(constants(k).args[0]),q.decode())))
    tree=ast.parse(b'\n'.join(q.splitlines()[6:-1]))
    compile(tree,'untouched-python','exec')
    # No imports, entry point, or real runtime resources in the simulated namespace.
    decl=[n for n in tree.body if isinstance(n,(ast.FunctionDef,ast.Assign))]
    g={'hashlib':hashlib,'ExitStack':ExitStack,'stat':stat}
    exec(compile(ast.Module(body=decl,type_ignores=[]),'synthetic-functions','exec'),g)
    previous={}
    exec(compile(src['21'],'pinned_pc_receipt','exec'),previous)
    pc={}
    exec(compile(reviewer,'pinned_review','exec'),pc)
    expected=next(line.split()[1] for line in body['records/reference.txt'].decode().splitlines() if line.startswith('SOFTWARE_ONLY_REFERENCE '))
    check('static reference bound on both sides',True,expected==g['EXPECT']==pc['EXPECTED'])
    check('original 244 byte file contract',244,g['SIZE'])
    check('reception request pinned',True,pc['REQUEST']==sha(q))
    check('fixed operand not the old identity list',False,g['NAME'].encode() in src['20'])
    demo=dict(handler='a'*64,receiver='b'*64,use='c'*64,pid=1000001)
    toy=typed(demo)
    tag=reference(toy)
    check('fictional different reference',False,expected==tag)
    check('fictional size',244,len(toy))
    ok,files,stops=trial(g,toy,tag)
    yes=b'{"downstream_release":false,"mode":"IDENTITY","rows":[{"parent":"CODE_REFERENCE_MATCH"}]}\n'
    no=b'{"downstream_release":false,"mode":"IDENTITY","rows":[{"parent":"NOT_FOUND"}]}\n'
    check('only allowed match',yes,ok)
    check('sole operand',(['CPU.parent27'],[3,4,5]),(files,stops))
    check('no invented success for absence',(no,[]),trial(g,toy,tag,'absent')[:2])
    for k,v in [('handler','d'*64),('receiver','d'*64),('use','d'*64),('pid',1000002)]:
        check('one changed '+k,(None,['CPU.parent27']),trial(g,typed(dict(demo,**{k:v})),tag)[:2])
    for why in ('host','link','readable','owner','hard','stop3','stop4','stop5'):
        check('refuse '+why+' before reading',(None,[]),trial(g,toy,tag,why)[:2])
    check('refuse changed inode',(None,['CPU.parent27']),trial(g,toy,tag,'replaced')[:2])
    check('refuse wrong length',(None,[]),trial(g,toy[:-1],tag)[:2])
    check('reject fictional input against genuine reference',None,trial(g,toy,expected)[0])
    check('PC refuse unbound fictional input','HOLD',pc['from_isolated_digest'](sha(toy)))
    pc['EXPECTED']=tag
    check('PC isolated synthetic comparison','CODE_REFERENCE_MATCH',pc['from_isolated_digest'](sha(toy)))
    check('PC one wrong synthetic byte','HOLD',pc['from_isolated_digest'](sha(toy[:-1]+b' ')))
    def feedback(packet=yes,err=b'',wrapper=0,**override):
        # This is fictional metadata, never looked up or allocated.
        m=dict(host='10.4.42.241',n=9,start='2000-01-01T00:00:00+00:00',end='2000-01-01T00:00:01+00:00',
               rc=0,request_sha256=sha(q),stdout_sha256=sha(packet),stderr_sha256=sha(err))
        m.update(override)
        return pc['on_authorized_receipt'](previous['inspect_once'],9,wrapper,q,typed(m),packet,err)
    check('match to PC','CODE_REFERENCE_MATCH',feedback())
    check('absence to PC','NOT_FOUND',feedback(no))
    for k,v in [('n',10),('host','test'),('rc',47),('rc','timeout'),('wrapper',1),('err',b'!'),
                ('stdout_sha256','d'*64),('request_sha256','e'*64),('stderr_sha256','a'*64)]:
        check('PC rejects '+k+' '+str(v)[:7],'HOLD',feedback(**{k:v}))
    for k,pkt in [('release',yes.replace(b'false',b'true')),('arbitrary',yes.replace(b'CODE_REFERENCE_MATCH',b'UNKNOWN')),
                  ('extra',yes.replace(b'{"parent"',b'{"leak":1,"parent"')),('trailing',yes+b'\n')]:
        check('PC refuses '+k,'HOLD',feedback(pkt))
    print('RESULT: PASS',file=out)

if __name__=='__main__':
    with (D/'records/check.txt').open('x',encoding='utf8',newline='\n') as out:
        try:run()
        except Exception:
            traceback.print_exc(file=out)
            raise
