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
import io, stat, ast, runpy, copy, json
from types import SimpleNamespace as NS
P={
 "37": [
  "cl1332_mtr_nuplan_118\\run_dev08_118_pc01\\REPORT_DEV08_I01_r2.md",
  "25f2cf3b11bf8a3aeefd027020cdccf67a42107baa5a3ada3c00fa0a1b319e77"
 ],
 "235": [
  "cl1332_mtr_nuplan_118\\exec\\site241\\remote\\d03_scoring_r3.sh",
  "3c09888670a906ee223316bf89ea3d62179566dfd33e2c5881a732ebc5690230"
 ],
 "245": [
  "cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\dev08_29n\\next_n\\step_o\\install_ready\\INSTALL_08_241.sh",
  "a104f28a4324fc4a08f1e4bd2a19da0ce196353e4d8178f21d0393be4d6d49eb"
 ],
 "247": [
  "cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\dev08_29n\\next_n\\step_o\\install_ready\\INSTALL_CONTRACT_08.json",
  "6728e5f07c7a7708743b32359f22b4ba7d883af83e31835d3aa50dc0495a946c"
 ],
 "260": [
  "cl_mainline_coord_resume_20261226\\takeover\\records\\receive_MT08SW29O01.txt",
  "312925ab5986f00da9f3288d7de628b111cd2f403b6a9feab662036d4814c3a9"
 ],
 "279": [
  "cl1332_mtr_nuplan_118\\exec\\site241\\remote\\r03_full.sh",
  "454094fcc9cafbf7f07156af6782b6f3b051626fd56d116d173ee546d5a0f109"
 ],
 "310": [
  "cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\dev08_29n\\next_n\\step_o\\install_ready\\ready2\\r2\\CONTACT_BINDING_08.json",
  "7c9506ee5058e4d5063d129c5b47b72b58430cdaf1cf23768d51f3e33182084e"
 ],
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
 "579": [
  "cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\dev08_29n\\next_n\\step_o\\install_ready\\ready2\\r2\\step_p\\release_a\\MODULES_29P.json",
  "f590662c6c4ec92ceadfbeec2847e9fcf2feef3f4de0ee471835b3a86810c6ff"
 ],
 "581": [
  "cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\dev08_29n\\next_n\\step_o\\install_ready\\ready2\\r2\\step_p\\release_a\\EVIDENCE_REQUEST_29P.json",
  "501b7956a8e8166277304e4514a61075993f347a2f606173562fb92ec5b73728"
 ],
 "619": [
  "cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\dev08_29n\\next_n\\step_o\\install_ready\\ready2\\r2\\step_p\\release_a\\step_q\\INSPECT_CL131_29Q.sh",
  "fc8c025f01d572e747f1f67244549d82ecb3d0ad2d85c2a600a8d83e9a3df373"
 ],
 "620": [
  "cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\dev08_29n\\next_n\\step_o\\install_ready\\ready2\\r2\\step_p\\release_a\\step_q\\map_q.py",
  "5aef4f45d491dde40ec56c3043fadf83a81a0ff042d234d829cb52eead710dcb"
 ],
 "621": [
  "cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\dev08_29n\\next_n\\step_o\\install_ready\\ready2\\r2\\step_p\\release_a\\step_q\\origins_q.py",
  "2af256b92649b334a729ea2b30f5ac215c32d18b5b6d8a159975f61cc9b95efc"
 ],
 "4063": [
  "cl_mainline_coord_resume_20261226\\takeover\\P06_REFERENCE_29H.json",
  "a4b4367f82530c0f6ff421caff600a95711eb88edabf0b9b200f9344614d70b0"
 ],
 "5820": [
  "cl131_post_seed2_tools\\SHA256SUMS_CL131_A.txt",
  "ec6f69150165caed2d30b78da4d294148d351ed0a305ef3af8638aff8a8a3dbd"
 ],
 "5832": [
  "cl_mainline_coord_resume_20261226\\takeover\\records\\bind131_29n.txt",
  "6c828e0d7c9e88219346b580fa2b7c5a0d67f778a973c27958a77e5ff02d128c"
 ],
 "7165": [
  "cl_mainline_coord_resume_20261226\\takeover\\records\\release131_29p_source\\cache_build.py",
  "fdafc9f08ac28cdb459d041a8a8957e7d470160f1f2f89702495473f49d6bea2"
 ],
 "8822": [
  "cl1332_mtr_nuplan_118\\dev08_adapter_29m\\29n\\next_n\\step_o\\ready2\\MAP_08_ADMIN.json",
  "a2de390f40bf2bbd91f56ad162087f01b284ce7af157233f5d553013be41a402"
 ],
 "8928": [
  "cl1332_mtr_nuplan_118\\dev08_adapter_29m\\29n\\next_n\\step_o\\ready2_link_r3\\records\\CURRENT_O_NUMPY.in.json",
  "a7769c00362de0d42d187fe7d82cf11276918a9b5eee156e34c0b1452293c9cf"
 ]
}
self_pin()
R={int(k):pin(k) for k in P}
M=NS(**{k:v for k,v in runpy.run_path(str(D/'map_q.py')).items() if not k.startswith('_')})
O=NS(**{k:v for k,v in runpy.run_path(str(D/'origins_q.py')).items() if not k.startswith('_')})
read=lambda k:json.loads(R[k])
lines=lambda k:M.strings(R[k])
art_raw=(D/'DEPLOYMENT_29Q.json').read_bytes()
ck('deployment approved locally',sha(art_raw),sys.argv[2])
info=json.loads(art_raw)
def ok(key,yes):
    ck('POS '+key,yes,True)
def negative(key,reason,func,*args):
    found='accepted'
    try:
        func(*args)
    except ValueError as e:
        found=str(e)
    ck('NEG '+key,found,reason)
def change(x,keys,value):
    obj=copy.deepcopy(x)
    y=obj
    for k in keys[:-1]:y=y[k]
    y[keys[-1]]=value
    return obj

env=read(8928)
base=read(4063)
contact=read(310)
sources={Path(P[str(i)][0]).name:R[i] for i in (7165,411,412,413,414)}
launch=lines(279)
core=json.loads(M.unique(lines(5832),'INDEPENDENT_LOCAL_3 '))
ok('Q1',info['p06']['entries']==base['inner'] and len(base['inner'])==15)
negative('Q1','06 root',M.installed06,R[235],launch,change(base,['bundle'],'other'),env)
ok('Q2',info['dev08']['entries']==contact['deployment']['members'] and len(info['dev08']['entries'])==16)
negative('Q2','08 destination',M.installed08,R[245],read(247),change(contact['deployment'],['destination'],'other'),R[260])
ok('Q3',info['cl131']['prior_three']==core and {x[0] for x in info['cl131']['unobserved']}==set(sources))
negative('Q3','CL131 A cl131.cache_build',M.release_rows,R[5820],launch,
    change(read(579),['cl131','cl131.cache_build','row','sha256'],'0'*64),core,env,sources)

wire=R[619]
header="""nvidia-smi --help >/dev/null || exit 69
set -eu
ulimit -c 0
export CUDA_VISIBLE_DEVICES='' LC_ALL=C
exec /usr/bin/python3 -IBS - <<'MT241_SOFTWARE_Q'
"""
ck('Q4 shell framing',wire.startswith(header.encode()) and wire.endswith(b'\nMT241_SOFTWARE_Q\n') and b'\r' not in wire,True)
body=wire.decode('ascii')[len(header):].removesuffix('MT241_SOFTWARE_Q\n')
tree=ast.parse(body)
ck('Q4 imports',[v.name for node in ast.walk(tree) if isinstance(node,ast.Import) for v in node.names],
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
        if case=='byte':
            s=self.data['cache_build.py']
            self.data['cache_build.py']=bytes([s[0]^1])+s[1:]
    def getuid(self):return 1000090
    def geteuid(self):return 1000090
    def uname(self):return NS(nodename='other' if self.case=='host' else 'newslab-server-241')
    def meta(self,n,replaced=False):
        is_dir=n<len(self.chain)
        name=self.chain[n] if is_dir else O.LEAVES[n-len(self.chain)]
        mode=stat.S_IFDIR if is_dir else stat.S_IFREG
        if self.case=='link' and name=='ledger.py':mode=stat.S_IFLNK
        inode=n+1+(100 if replaced else 0)
        size=0 if is_dir else len(self.data[name])
        return NS(st_dev=5,st_ino=inode,st_mode=mode,st_size=size,st_mtime_ns=1,st_ctime_ns=2)
    def open(self,name,flags,dir_fd=None):
        n=len(self.opened)
        if n<len(self.chain):
            if (name,flags,dir_fd)!=(self.chain[n],7,n-1 if n else None):raise AssertionError('directory')
            if self.case=='ancestor' and n==5:raise OSError()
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
            return self.meta(7+O.LEAVES.index(name),self.case=='replace' and name=='native_rows.py' and len(self.names)==5)
        if self.chain[dir_fd+1]!=name:raise AssertionError('ancestor')
        return self.meta(dir_fd+1)
    def fstat(self,n):
        if n not in self.opened:raise AssertionError('closed')
        return self.meta(n)
    def read(self,n,count):
        x=self.offset[n]
        raw=self.data[self.opened[n]][x:x+min(count,383)]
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
    ck('Q4 handles closed '+case,fs.opened,{})
    return rc,stream.getvalue().encode('ascii'),fs

rc,frame,fs=fake('usual')
ck('Q4 files',fs.names,list(O.LEAVES))
ck('Q4 root','/'+ '/'.join(fs.chain[1:]),info['cl131']['root'])
ck('Q4 full input',sum(fs.offset.values()),sum(len(x) for x in sources.values()))
ok('Q4',rc==0 and frame.startswith(b'MT241 CL131-A STATIC 5\n') and frame.endswith(b'END MT241\n'))
for fault,expected in [('host',70),('ancestor',71),('link',72),('byte',73),('replace',74)]:
    code,out,disk=fake(fault)
    ck('NEG Q4 '+fault,(code,len(out)),(expected,0))
    if fault=='host':ck('Q4 no access',disk.steps,[])
    if fault=='link':ck('Q4 link not opened','ledger.py' in disk.names,False)
args=[wire,0,0,frame,b'',R[5820],sources]
result=O.mounted(*args)
ok('Q5',result['status']=='STATIC_ONLY' and len(result['extra'])==5 and
   all(result['extra'][k]==read(579)['cl131'][k]['row'] for k in result['extra']))
for i,value,code in [(0,wire+b'x','wire'),(1,71,'exit'),(2,1,'wrapper'),(3,frame[:-1],'stdout'),(4,b'x','stderr'),(5,R[5820]+b'x','release')]:
    altered=list(args)
    altered[i]=value
    negative('Q5 '+code,code,O.mounted,*altered)
# Example release data exist only in memory. No host reading or version inference.
docs={'gate_source':b'# synthetic gate\n','python':b'fake interpreter build','h5py':b'fake extension lock'}
def soft(path,k):
    return {'path':path,'real':path,'sha256':sha(k)}
rt=env['runtime']
ep=rt['modules']['h5py']['path']
so=ep.rsplit('/',1)[0]+'/mock.so'
example={'origin':'INDEPENDENT_RELEASE','host':rt['host'],'scope':env['scope'],
 'documents':{k:sha(v) for k,v in docs.items()},
 'gate':soft(rt['modules']['cl149_gate']['path'],docs['gate_source']),
 'python':{'alias':env['alias'],'file':rt['python'],'version':'3.10.999'},
 'h5py':{'entry':soft(ep,b'fixture'),'version':'mock','native':{'h5py.mock':soft(so,b'extension')}}}
def attach(x,d):
    packet=M.compact(x)
    return O.project(R[8928],packet,sha(packet),d)
verified=attach(example,docs)
ok('Q6',verified['runtime']['modules']['cl149_gate']==example['gate'] and verified['documents']['gate_source']==sha(docs['gate_source']))
negative('Q6','gate release',attach,change(example,['gate','sha256'],'a'*64),docs)
ok('Q7',verified['runtime']['python']==info['origins']['binary'] and verified['runtime']['versions']['python']=='3.10.999')
negative('Q7','python build',attach,change(example,['python','file','sha256'],'1'*64),docs)
ok('Q8',verified['native']['h5py.mock']==example['h5py']['native']['h5py.mock'] and
   verified['documents']['deployment'] is None and verified['imports']==env['imports'] and
   verified['history']==env['history'] and verified['peer']==env['peer'] and verified['alias']==env['alias'])
negative('Q8','h5py distribution',attach,change(example,['h5py','native'],{}),docs)
negative('Q8 document','document h5py',attach,example,dict(docs,h5py=b'other'))
negative('Q8 independent','issuer projection',O.project,R[8928],M.compact(example),'2'*64,docs)
ok('Q9',info['admin08']['ordinal']['reference'] is None and info['admin08']['formal_only']['formal_sha256']=='indices.formal')
negative('Q9','08 I01 formal_sha256',M.map08,lines(37),change(read(8822),['C2','formal_sha256'],'C7837:132.indices.certificate'),contact,read(581))
ok('Q10',info['admin08']['groups']['groups'] is None and info['admin08']['groups']['provenance'] is None
   and info['enabled'] is False and info['send'] is False and info['read_data'] is False)
negative('Q10','08 grouping provenance',M.map08,lines(37),read(8822),contact,change(read(581),['dev08','parts','groups','provenance'],'b'*64))
ck('deployment stable',sha((D/'DEPLOYMENT_29Q.json').read_bytes()),sys.argv[2])
for k in (619,620,621):
    ck(str(k)+' stable',sha((T/P[str(k)][0]).read_bytes()),P[str(k)][1])
self_pin()
print('RESULT: PASS')
