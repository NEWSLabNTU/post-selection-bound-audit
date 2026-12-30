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
import ast, difflib, io, json, stat
from types import SimpleNamespace as NS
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
 "658": [
  "cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\dev08_29n\\next_n\\step_o\\install_ready\\ready2\\r2\\step_p\\release_a\\step_q\\step_q3\\LOCATE_CL131_29Q3.sh",
  "6e6fc98aa6c2df14aafb92b50e547db6fdcc6fc2a4bf2f757d0e9feca140916f"
 ],
 "5820": [
  "cl131_post_seed2_tools\\SHA256SUMS_CL131_A.txt",
  "ec6f69150165caed2d30b78da4d294148d351ed0a305ef3af8638aff8a8a3dbd"
 ],
 "7165": [
  "cl_mainline_coord_resume_20261226\\takeover\\records\\release131_29p_source\\cache_build.py",
  "fdafc9f08ac28cdb459d041a8a8957e7d470160f1f2f89702495473f49d6bea2"
 ],
 "7533": [
  "cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\dev08_29n\\next_n\\step_o\\install_ready\\ready2\\r2\\step_p\\release_a\\step_q\\INSPECT_CL131_29Q.sh",
  "fc8c025f01d572e747f1f67244549d82ecb3d0ad2d85c2a600a8d83e9a3df373"
 ],
 "7556": [
  "cl131_post_seed2_tools\\phase_b\\ssh_log\\12861_10.4.42.241\\meta.json",
  "36f480183eb258f355ef54d3b46426b7690af6070d121e0055f347a573ff3b23"
 ],
 "7557": [
  "cl131_post_seed2_tools\\phase_b\\ssh_log\\12861_10.4.42.241\\stdout.txt",
  "e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855"
 ],
 "7558": [
  "cl131_post_seed2_tools\\phase_b\\ssh_log\\12861_10.4.42.241\\stderr.txt",
  "e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855"
 ],
 "7559": [
  "cl131_post_seed2_tools\\phase_b\\ssh_log\\12861_10.4.42.241\\request.txt",
  "37b14849dfb11322c35f6650de48598df0fd9da5c65508f778e1f0b63e416de7"
 ]
}
self_pin()
ticket_id,proof_id=sys.argv[2:4]
P['plan']=[str((D/'PLAN_Q3.md').relative_to(T)),ticket_id]
P['proof']=[str((D/'CLAIMS_PLAN_Q3.txt').relative_to(T)),proof_id]
plan=ticket('plan','proof')
ck('plan identifies tested pair',all(any(x in l for l in plan) for x in [sys.argv[1],P['658'][1]]),True)
R={k:pin(k) for k in [658,7533,5820,7165,411,412,413,414,7556,7557,7558,7559]}
prior,wire=R[7533],R[658]
m=json.loads(R[7556])
ck('previous ticket',(m['n'],m['host'],m['rc']),(12861,'10.4.42.241',73))
ck('meta vs original LF request',m['request_sha256'],sha(prior))
for k,field in [(7557,'stdout'),(7558,'stderr')]:
    ck(field+' raw length',len(R[k]),0)
    ck(field+' meta',m[field+'_sha256'],sha(R[k]))
ck('stored request compared to LF with CRLF serialization',R[7559]==prior.replace(b'\n',b'\r\n'),True)
ck('stored request CRLF count',R[7559].count(b'\r\n'),prior.count(b'\n'))
print('ADMIN time',m['start'],m['end'],'previous result remains STOP')
leaves=('cache_build.py','native_rows.py','ledger.py','semantics.py','model_adapter.py')
O=NS(LEAVES=leaves)
sources={Path(P[str(i)][0]).name:R[i] for i in (7165,411,412,413,414)}
ck('source order',tuple(sources),leaves)
manifest=[x.split('  ./tools/cl131/',1) for x in R[5820].decode('utf-8-sig').splitlines() if '  ./tools/cl131/' in x]
expected=[]
for name,b in sources.items():
    ck('A row '+name,[h for h,n in manifest if n==name],[sha(b)])
    expected.append((name,len(b),sha(b)))
    lf=b.replace(b'\r\n',b'\n')
    print('LOCAL SOFTWARE ONLY',name,'raw',len(b),'lone LF',b.count(b'\n')-b.count(b'\r\n'),'CRLF',b.count(b'\r\n'),'LF length',len(lf),'CRLF length',len(lf)+lf.count(b'\n'))
old=prior.decode('ascii').splitlines(keepends=True)
new=wire.decode('ascii').splitlines(keepends=True)
edits={41:'LENGTH',48:'EARLY_EOF',51:'TRAILING',53:'SHA256'}
ck('original 73 sites',[i for i,row in enumerate(old,1) if row.rstrip().endswith(', 73)')],list(edits))
patch=list(old)
for i,v in edits.items():
    patch[i-1]=old[i-1].replace(', 73)',', 73, name, "'+v+'")')
patch[18]='def need(ok, n, leaf=None, reason=None):\n'
patch[20:20]=['        if n == 73:\n','            sys.stdout.write("MT241-Q3 STOP %s %s\\n" % (leaf, reason))\n','            sys.stdout.flush()\n']
def exact(x):
    return x==''.join(patch).encode('ascii')
ck('only named edits',exact(wire),True)
ck('NEG changed threshold',exact(wire.replace(b'== length, 73',b'<= length, 73',1)),False)
with (D/'records'/'locate.diff').open('xb') as f:
    f.write(''.join(difflib.unified_diff(old,new,'INSPECT_CL131_29Q.sh','LOCATE_CL131_29Q3.sh')).encode('ascii'))

header="""nvidia-smi --help >/dev/null || exit 69
set -eu
ulimit -c 0
export CUDA_VISIBLE_DEVICES='' LC_ALL=C
exec /usr/bin/python3 -IBS - <<'MT241_SOFTWARE_Q'
"""
ck('Q3 shell framing',wire.startswith(header.encode()) and wire.endswith(b'\nMT241_SOFTWARE_Q\n') and b'\r' not in wire,True)
body=wire.decode('ascii')[len(header):].removesuffix('MT241_SOFTWARE_Q\n')
tree=ast.parse(body)
ck('Q3 imports',[v.name for node in ast.walk(tree) if isinstance(node,ast.Import) for v in node.names],
   ['os','stat','hashlib','sys'])
candidate=compile(tree,'<isolated-29Q-software-body>','exec')
class Disk:
    O_RDONLY=0
    O_NOFOLLOW=1
    O_DIRECTORY=2
    O_CLOEXEC=4
    O_NONBLOCK=8
    def __init__(self,case):
        self.case=case
        self.opened={}
        self.offset={}
        self.steps=[]
        self.names=[]
        self.chain=['/','home','thsxw','cl131','formal_s20261007','code','cl131']
        self.data=dict(sources)
        self.visited=[]
        if case[0]=='flip':
            s=self.data[case[1]]
            self.data[case[1]]=bytes([s[0]^1])+s[1:]
    def getuid(self):return 1000090
    def geteuid(self):return 1000090
    def uname(self):return NS(nodename='newslab-server-241')
    def meta(self,n):
        is_dir=n<len(self.chain)
        name=self.chain[n] if is_dir else O.LEAVES[n-len(self.chain)]
        mode=stat.S_IFDIR if is_dir else stat.S_IFREG
        if self.case==('size',name):size_extra=1
        else:size_extra=0
        inode=n+1
        size=0 if is_dir else len(self.data[name])+size_extra
        return NS(st_dev=5,st_ino=inode,st_mode=mode,st_size=size,st_mtime_ns=1,st_ctime_ns=2)
    def open(self,name,flags,dir_fd=None):
        n=len(self.opened)
        if n<len(self.chain):
            if (name,flags,dir_fd)!=(self.chain[n],7,n-1 if n else None):raise AssertionError('directory')
        else:
            if (name,flags,dir_fd)!=(O.LEAVES[n-len(self.chain)],13,6):raise AssertionError('leaf')
            self.names.append(name)
        self.opened[n]=name
        self.offset[n]=0
        self.steps.append(name)
        return n
    def stat(self,name,*,dir_fd,follow_symlinks):
        if follow_symlinks is not False or dir_fd not in self.opened:raise AssertionError('stat')
        if dir_fd==6:
            self.visited.append(name)
            return self.meta(7+O.LEAVES.index(name))
        if self.chain[dir_fd+1]!=name:raise AssertionError('ancestor')
        return self.meta(dir_fd+1)
    def fstat(self,n):
        if n not in self.opened:raise AssertionError('closed')
        return self.meta(n)
    def read(self,n,count):
        x=self.offset[n]
        name=self.opened[n]
        if self.case==('short',name) and x>0:return b''
        if self.case==('tail',name) and x==len(self.data[name]):return b'x'
        raw=self.data[name][x:x+min(count,383)]
        self.offset[n]+=len(raw)
        return raw
    def close(self,n):
        del self.opened[n]

def fake(case):
    fs=Disk(case)
    stream=io.StringIO()
    syst=NS(flags=NS(isolated=1,no_site=1),dont_write_bytecode=True,stdout=stream)
    allowed={'os':fs,'sys':syst,'stat':stat,'hashlib':hashlib}
    def local_import(name,*args):
        return allowed[name]
    env0={'__builtins__':dict(__import__=local_import,SystemExit=SystemExit,OSError=OSError,
                                bool=bool,len=len,reversed=reversed,enumerate=enumerate)}
    rc=0
    try:
        exec(candidate,env0)
    except SystemExit as e:
        rc=e.code
    ck('Q3 handles closed '+repr(case),fs.opened,{})
    return rc,stream.getvalue().encode('ascii'),fs


rows,=[ast.literal_eval(t.value) for t in tree.body if isinstance(t,ast.Assign) and t.targets[0].id=='FILES']
ck('fixed five A source tuple',rows,tuple(expected))
positive=('MT241 CL131-A STATIC 5\n'+''.join('%s %d %s\n'%row for row in expected)+'END MT241\n').encode('ascii')
rc,out,disk=fake(('normal',None))
ck('POS complete frame',(rc,out),(0,positive))
ck('all opened',disk.names,list(leaves))
ck('all read exactly',sum(disk.offset.values()),sum(map(len,sources.values())))
ck('all checked again',disk.visited,list(leaves)*2)
for i,name in enumerate(leaves):
    for typ,category in [('size','LENGTH'),('short','EARLY_EOF'),('tail','TRAILING'),('flip','SHA256')]:
        code,data,disk=fake((typ,name))
        tag=name+' '+typ
        ck('stat sequence '+tag,disk.visited,list(leaves[:i+1]))
        ck('open sequence '+tag,disk.names,list(leaves[:i+int(typ!='size')]))
        ck('NEG 73 '+tag,(code,data),(73,('MT241-Q3 STOP '+name+' '+category+'\n').encode('ascii')))
for k in (658,7533):ck('stable '+str(k),sha((T/P[str(k)][0]).read_bytes()),P[str(k)][1])
self_pin()
print('RESULT: PASS')
