from pathlib import Path
import hashlib, re, sys
D=Path(__file__).resolve().parent
T=Path(r"D:\Codex\2026-10-23\task-5")
def sha(data):
    return hashlib.sha256(data).hexdigest()
def ck(key,obs,want):
    print(key,'observed=',obs,'expected=',want,flush=True)
    if obs != want:
        raise SystemExit(1)
def pin(i):
    name,want=P[str(i)]
    file=T/name
    ck(f'C{i} file {name}',file.is_file(),True)
    raw=file.read_bytes()
    ck(f'C{i} hash',sha(raw),want)
    return raw
def self_pin():
    ck('script',sha(Path(__file__).read_bytes()),sys.argv[1])
def ticket(doc,receipt):
    proof=pin(receipt).decode('utf-8-sig').splitlines()
    ck('last',proof[-1],'RESULT: PASS')
    raw=pin(doc)
    ck('filled',[x for x in proof if x.startswith('draft sha256 after fill: ')],['draft sha256 after fill: '+sha(raw)])
    return raw.decode('utf-8-sig').splitlines()
import base64, io, json, zipfile, types
P={
 "411": [
  "cl131_post_seed2_tools\\tools\\cl131\\native_rows.py",
  "a0141efdc0fec21a4a3a21985e53b1d52af438e774cdf2974a772fe4d0f1a8aa"
 ],
 "412": [
  "cl131_post_seed2_tools\\tools\\cl131\\ledger.py",
  "45cecb1b2bd74d0e39a24aaf50555ab024e037bd3a7e542a0f1fb76a69df03f5"
 ],
 "413": [
  "cl131_post_seed2_tools\\tools\\cl131\\semantics.py",
  "ca3bd07a307617417c66ff6d2429ad6d857635db74de5358fd1eba8ea7ee6289"
 ],
 "414": [
  "cl131_post_seed2_tools\\tools\\cl131\\model_adapter.py",
  "24348af8c2644459982e3c190cc25e6d29945647fa66e6844fa6ebf80c461ccb"
 ],
 "688": [
  "cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\dev08_29n\\next_n\\step_o\\install_ready\\ready2\\r2\\step_p\\release_a\\step_q\\step_q3\\step_q4\\install_4.sh.in",
  "3625b0338f6b810e70f4289a937cd72ab5f4a7e25dfe61940fdccb3b617e3110"
 ],
 "689": [
  "cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\dev08_29n\\next_n\\step_o\\install_ready\\ready2\\r2\\step_p\\release_a\\step_q\\step_q3\\step_q4\\readback_4.py",
  "330b18bb6b04c733c98780fdb966636c4bb17cdb7f80a5979690a9df3577065b"
 ],
 "5820": [
  "cl131_post_seed2_tools\\SHA256SUMS_CL131_A.txt",
  "ec6f69150165caed2d30b78da4d294148d351ed0a305ef3af8638aff8a8a3dbd"
 ],
 "5821": [
  "cl131_post_seed2_tools\\tools\\cl131\\__init__.py",
  "989f1fc5d0d5cb71f5ad67a55751b0d6e16c4684b19f73c59a6f0ae2a624c126"
 ],
 "5822": [
  "cl131_post_seed2_tools\\tools\\cl131\\common.py",
  "26b6cd53f62f0338f41668a4da7526b055c24b6fc907240e8dff84dce12211aa"
 ],
 "5823": [
  "cl131_post_seed2_tools\\tools\\cl131\\scoring.py",
  "3c8b467814eb20aa9fe3df65785c8776c9eef127cfd809133fb70c77845f3231"
 ],
 "7165": [
  "cl_mainline_coord_resume_20261226\\takeover\\records\\release131_29p_source\\cache_build.py",
  "fdafc9f08ac28cdb459d041a8a8957e7d470160f1f2f89702495473f49d6bea2"
 ]
}
self_pin()
P['plan']=[str((D/'PLAN_PACK4.md').relative_to(T)),sys.argv[2]]
P['claim']=[str((D/'CLAIMS_PLAN_PACK4.txt').relative_to(T)),sys.argv[3]]
plan=ticket('plan','claim')
ck('plan locks this script',any(sys.argv[1] in row for row in plan),True)
fixed={i:pin(i) for i in [5820,5821,5822,5823,7165,411,412,413,414,688,689]}
S={Path(P[str(i)][0]).name:fixed[i] for i in [5821,5822,5823,7165,411,412,413,414]}
def canonical(x):
    return (json.dumps(x,sort_keys=True,ensure_ascii=True,separators=(',',':'))+'\n').encode('ascii')
def emit(n,b):
    with (D/n).open('xb') as stream:stream.write(b)
    ck('saved '+n,sha((D/n).read_bytes()),sha(b))
rcv=types.ModuleType('readback_4')
exec(compile(fixed[689],'readback_4.py','exec'),rcv.__dict__)
ck('order',list(S),rcv.LEAVES)
ck('A manifest',sha(fixed[5820]),rcv.A)
root='/home/thsxw/cl829_mtr_scoring/p06_cl131_a_29q4_01'
ck('prefix',rcv.ROOT,root)
import ast, stat, builtins, copy, difflib
from types import SimpleNamespace as NS
def artifact(n,i):
    b=(D/n).read_bytes()
    ck('external '+n,sha(b),sys.argv[i])
    return b
bundle,release,three,wire,expected,contact=[artifact(n,i) for i,n in enumerate((
    'CL131_A_8.zip','RELEASE_4.json','THREE_4.txt','INSTALL_CL131_29Q4.sh','EXPECTED_4.txt','CONTACT_4.json'),4)]
ck('independent root',root,'/home/thsxw/cl829_mtr_scoring/p06_cl131_a_29q4_01')
pins={'archive':sha(bundle),'release':sha(release),'request':sha(wire)}
pub=json.loads(release)
c=json.loads(contact)
ck('contact pins',c['pins'],pins)
ck('contact settings',(c['authorization'],c['expected_only'],c['host'],c['import_root'],c['receiver'],
  c['stdout_sha256'],c['stderr_sha256'],c['ssh_rc'],c['wrapper_rc']),
  (False,True,'newslab-server-241',root,sha(fixed[689]),sha(expected),sha(b''),0,0))
ck('archive and projections',(pub['manifest_sha256'],pub['archive_sha256'],pub['three_sha256'],c['three_sha256'],
    pub['import_root'],pub['package'],pub['authorization'],pub['status']),
   (sha(fixed[5820]),sha(bundle),sha(three),sha(three),root,root+'/cl131',False,'PROPOSED_LOCATION_ONLY'))
ck('three fixed format',three==b'INDEPENDENT_LOCAL_3 '+canonical(pub['core']),True)
ck('core identifiers',sorted(pub['core']),['cl131','cl131.common','cl131.scoring'])
ck('companion count',len(pub['companion']),5)
ck('binding',{**pub['core'],**pub['companion']},rcv.files())
with zipfile.ZipFile(io.BytesIO(bundle)) as z:
    ck('archive names',z.namelist(),['cl131/'+n for n in S])
    for n,b in S.items():
        raw=z.read('cl131/'+n)
        ck('release exact '+n,raw==b,True)
        ck('member '+n,pub['members'][n],[len(b),sha(b)])
        ck('line endings '+n,raw.count(b'\r\n'),b.count(b'\r\n'))
prefix=b"builtin printf '%s\\n' '"
suffix=b"' | /usr/bin/python3 -IBS -\n"
head,body=wire.split(prefix)
ck('shell prefix',head,fixed[688].split(prefix)[0])
ck('first call',head.splitlines()[0],b'nvidia-smi --help >/dev/null || exit 70')
ck('pipe and no interpolation',body.endswith(suffix) and b"'" not in body[:-len(suffix)] and b'\r' not in wire,True)
body=body[:-len(suffix)]
tree=ast.parse(body)
actual=ast.literal_eval(tree.body[-1].exc.args[0].args[0])
ck('embedded bundle',base64.b64decode(actual,validate=True)==bundle,True)
ck('no old tree',b'formal_s20261007' in wire,False)
paths=['/','/home','/home/thsxw','/home/thsxw/cl829_mtr_scoring',root,root+'/cl131']
class FS:
    O_RDONLY=0
    O_DIRECTORY=1
    O_NOFOLLOW=2
    O_CLOEXEC=4
    O_WRONLY=8
    O_EXCL=16
    O_CREAT=32
    O_NONBLOCK=64
    environ={'CUDA_VISIBLE_DEVICES':''}
    def __init__(self,fault):
        self.fault=fault
        self.nodes=dict.fromkeys(paths[:4])
        if fault=='occupied':self.nodes[root]=None
        self.handles={}
        self.count=0
        self.made=[]
        self.bad=None
    def getuid(self):return 1000090
    def geteuid(self):return self.getuid()
    def umask(self,value):return value
    def resolve(self,name,d):
        if d is None and name=='/':return '/'
        path=self.handles[d][0].rstrip('/')+'/'+name
        if path not in paths and path not in {paths[-1]+'/'+n for n in S}:
            self.bad=path
            raise AssertionError(path)
        return path
    def open(self,name,flags,mode=None,dir_fd=None):
        p=self.resolve(name,dir_fd)
        if flags==62 and p not in self.nodes and mode==0o600 and p.startswith(paths[-1]+'/'):
            self.nodes[p]=bytearray()
            self.made.append(p)
        elif not (p in self.nodes and flags==(7 if self.nodes[p] is None else 70)):
            self.bad=(p,flags)
            raise AssertionError(self.bad)
        self.count+=1
        self.handles[self.count]=[p,flags,0]
        return self.count
    def close(self,fd):del self.handles[fd]
    def mkdir(self,name,mode,*,dir_fd):
        p=self.resolve(name,dir_fd)
        if p in self.nodes:raise FileExistsError()
        if p not in paths[4:] or mode!=0o700:raise AssertionError(p)
        self.nodes[p]=None
        self.made.append(p)
    def metadata(self,p):
        b=self.nodes[p]
        mode=stat.S_IFDIR|0o700 if b is None else stat.S_IFREG|0o600
        return NS(st_dev=8,st_ino=list(self.nodes).index(p)+8,st_mode=mode,st_size=len(b or b''),
          st_mtime_ns=1,st_ctime_ns=2,st_nlink=1,st_uid=self.getuid())
    def stat(self,name,*,dir_fd,follow_symlinks):
        if follow_symlinks is not False:raise AssertionError('link')
        return self.metadata(self.resolve(name,dir_fd))
    def fstat(self,fd):return self.metadata(self.handles[fd][0])
    def fstatvfs(self,fd):return NS(f_frsize=4096,f_bsize=4096,f_bavail=300, f_files=400,f_favail=240)
    def fsync(self,fd):self.handles[fd]
    def read(self,fd,n):
        path,f,x=self.handles[fd]
        if f!=70:raise AssertionError(path)
        buf=bytes(self.nodes[path][x:x+min(n,877)])
        if self.fault=='flip' and path.endswith('/ledger.py') and x==0:
            buf=bytes([buf[0]^1])+buf[1:]
        self.handles[fd][2]+=len(buf)
        return buf
    def write(self,fd,data):
        path,f,x=self.handles[fd]
        if f!=62:raise AssertionError(path)
        self.nodes[path].extend(data[:637])
        return min(len(data),637)
    def listdir(self,fd):
        p=self.handles[fd][0]
        if p not in paths[4:]:raise AssertionError(p)
        return [v.rsplit('/',1)[1] for v in self.nodes if v.rsplit('/',1)[0]==p]
def trial(case):
    fs=FS(case)
    out,err=io.StringIO(),io.StringIO()
    sy=NS(stdout=out,stderr=err,version_info=(3,10),platform='linux',
          flags=NS(isolated=1,no_site=1),dont_write_bytecode=True)
    mods=dict(base64=base64,hashlib=hashlib,io=io,json=json,stat=stat,zipfile=zipfile,os=fs,sys=sy,
       pwd=NS(getpwuid=lambda uid:NS(pw_name='thsxw',pw_dir='/home/thsxw')),
       socket=NS(gethostname=lambda:'other' if case=='host' else 'newslab-server-241'),
       resource=NS(RLIMIT_CORE=7,getrlimit=lambda limit:(0,0)))
    def importer(name,*args):return mods[name]
    space={'__builtins__':dict(vars(builtins),__import__=importer)}
    b=body
    if case=='archive':
        offset=b.index(b'    b"'+actual[:24])+6
        b=b[:offset]+(b'A' if b[offset]!=65 else b'B')+b[offset+1:]
    try:
        exec(compile(b,'<mock-install-4>','exec'),space)
    except SystemExit as e:
        code=e.code
    ck('mock path whitelist '+case,fs.bad,None)
    ck('mock closed '+case,fs.handles,{})
    return code,out.getvalue().encode(),err.getvalue().encode(),fs
code,out,err,fs=trial('ok')
ck('POS install',(code,err,out==expected),(0,b'',True))
ck('only two new directories and eight files',fs.made,paths[4:]+[paths[-1]+'/'+n for n in S])
for n,b in S.items():
    ck('POS reread '+n,bytes(fs.nodes[paths[-1]+'/'+n])==b,True)
for case,want in [('host',71),('archive',72),('occupied',74),('flip',76)]:
    status,stdout,stderr,disk=trial(case)
    ck('NEG install '+case,(status,stdout,stderr),(want,b'',('MT241-Q4 STOP %d\n'%want).encode()))
    if want!=76:ck('no writes '+case,disk.made,[])
    else:ck('leave all on failure',disk.made,fs.made)
m=dict(n=1,rc=0,host='10.4.42.241',request_sha256=sha(wire),stdout_sha256=sha(out),stderr_sha256=sha(err))
args=[pins,wire,release,bundle,S,1,m,0,out,err]
answer=rcv.readback(*args)
ck('POS receipt',answer,dict(status='STATIC8_ONLY',release=sha(release),files=rcv.files(),
                            first_installation='UNVERIFIED',authorization=False))
for idx,value,why in [(1,wire+b'X','dispatch'),(2,release+b'X','dispatch'),(3,bundle+b'X','dispatch'),
                      (4,dict(S,ledger_py=b'z'),'members'),(5,2,'ticket'),(6,dict(m,rc=73),'exit'),
                      (7,1,'exit'),(8,out[:-1],'stdout'),(9,b'err','stderr')]:
    alt=list(args)
    alt[idx]=value
    got='accepted'
    try:rcv.readback(*alt)
    except ValueError as e:got=str(e)
    ck('NEG receipt '+str(idx),got,why)
self_pin()
print('RESULT: PASS')
