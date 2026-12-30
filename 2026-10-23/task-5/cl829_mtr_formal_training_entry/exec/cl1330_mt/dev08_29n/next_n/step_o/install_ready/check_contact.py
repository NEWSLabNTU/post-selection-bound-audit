"""One local test of new packaging and the POSIX boundary in an in-memory double."""
import ast, base64, builtins, contextlib, hashlib, io, json, runpy, shlex, stat, sys
from pathlib import Path
from types import SimpleNamespace as N
H=Path(__file__).resolve().parent
def sha(raw):
    return hashlib.sha256(raw).hexdigest()
def eq(tag,observed,expected):
    print(tag,'observed=',observed,'expected=',expected,flush=True)
    if observed!=expected:raise SystemExit(1)
def load(path,h):
    raw=path.read_bytes()
    eq(path.name,sha(raw),h)
    return raw

class FS:
    O_RDONLY=0
    O_WRONLY=1
    O_CREAT=64
    O_DIRECTORY=65536
    O_NOFOLLOW=131072
    O_EXCL=128
    O_NONBLOCK=2048
    def __init__(self,case):
        self.case=case
        self.host="other" if case=="host" else "newslab-server-241"
        self.user="other" if case=="user" else "thsxw"
        self.home="/home/thsxw"
        self.parent=self.home+"/cl829_mtr_scoring"
        self.top=self.parent+"/dev08_29o_software_01"
        self.environ={"CUDA_VISIBLE_DEVICES":"0" if case=="gpu" else ""}
        self.path=N(realpath=lambda s:s,isabs=lambda s:s.startswith("/"))
        self.modes={self.home:0o755,self.parent:0o777 if case=="parent" else 0o755}
        if case=="occupied":self.modes[self.top]=0o700
        self.blocks={}
        self.fd={}
        self.off={}
        self.counter=2
        self.writes=[]
        self.reads=[]
        self.listed=[]
        self.dirs=[]
        self.badops=[]
    def getuid(self):return 205
    def geteuid(self):return 205
    def umask(self,m):return 0o077
    def fstatvfs(self,fd):
        return N(f_frsize=4096,f_bsize=4096,f_bavail=0 if self.case=="space" else 400,
                 f_files=100,f_favail=80)
    def pathat(self,name,fd):
        return name if fd is None else self.fd[fd]+"/"+name
    def mkdir(self,name,mode,*,dir_fd):
        p=self.pathat(name,dir_fd)
        if p in self.modes:raise FileExistsError()
        if mode!=0o700 or p not in (self.top,self.top+"/wfledger"):
            self.badops.append("mkdir")
            raise ValueError()
        self.modes[p]=mode
        self.dirs.append(p)
    def open(self,name,flags,mode=511,*,dir_fd=None):
        p=self.pathat(name,dir_fd)
        if not flags & self.O_NOFOLLOW:
            self.badops.append("follow")
            raise ValueError()
        if flags & self.O_DIRECTORY:
            if p not in self.modes:raise FileNotFoundError()
        elif flags & self.O_CREAT:
            if not flags & self.O_EXCL or not flags & self.O_WRONLY or p in self.blocks or mode!=0o600 or not p.startswith(self.top+"/"):
                self.badops.append("new")
                raise ValueError()
            self.writes.append(p)
            self.blocks[p]=bytearray()
            self.modes[p]=mode
        else:
            self.reads.append(p)
            if p not in self.blocks:raise FileNotFoundError()
        self.counter+=1
        self.fd[self.counter]=p
        self.off[self.counter]=0
        return self.counter
    def close(self,fd):self.fd.pop(fd)
    def write(self,fd,data):
        if self.case=="write":raise OSError()
        part=data[:501]
        self.blocks[self.fd[fd]].extend(part)
        return len(part)
    def read(self,fd,length):
        p=self.fd[fd]
        i=self.off[fd]
        data=bytes(self.blocks[p][i:i+min(length,503)])
        self.off[fd]+=len(data)
        if self.case=="corrupt" and p==self.top+"/mtr_binding.py" and i==0 and data:
            return bytes([data[0]^1])+data[1:]
        return data
    def fsync(self,fd):return self.fd[fd]
    def stat(self,name,*,dir_fd=None,follow_symlinks=False):
        p=self.pathat(name,dir_fd)
        mode=self.modes[p]
        isfile=p in self.blocks
        n=2 if self.case=="link" and p==self.top+"/access_io.py" else 1
        return N(st_mode=mode|(stat.S_IFREG if isfile else stat.S_IFDIR),st_dev=1,st_ino=p,
                 st_uid=205,st_nlink=n,st_size=len(self.blocks.get(p,b"")))
    def fstat(self,fd):return self.stat(self.fd[fd])
    def listdir(self,fd):
        path=self.fd[fd]
        self.listed.append(path)
        result=[p.rsplit("/",1)[1] for p in self.modes if p.rsplit("/",1)[0]==path]
        if self.case=="extra" and path==self.top:result.append("shadow.py")
        return result

def run(body,fs,admin=False):
    fake=N(platform="linux",version_info=(3,10),argv=["-"],flags=N(isolated=1,no_site=1),dont_write_bytecode=True)
    modules=dict(os=fs,sys=fake,pwd=N(getpwuid=lambda u:N(pw_name=fs.user,pw_dir=fs.home)),
                 resource=N(RLIMIT_CORE=4,getrlimit=lambda k:(0,0)),socket=N(gethostname=lambda:fs.host))
    def replace(name,*args,**kwargs):
        if name in modules:return modules[name]
        if name not in ("base64","hashlib","io","json","stat","zipfile"):raise AssertionError(name)
        return builtins.__import__(name,*args,**kwargs)
    out,err=io.StringIO(),io.StringIO()
    fake.stderr=err
    ns={"__builtins__":dict(vars(builtins),__import__=replace)}
    code=compile(body,"<PC-memory>","exec")
    with contextlib.redirect_stdout(out),contextlib.redirect_stderr(err):
        try:exec(code,ns)
        except SystemExit as stop:return stop.code,out.getvalue().encode(),err.getvalue().encode()
    raise AssertionError("no terminal return")

def parse(request,source,kind):
    head=("nvidia-smi --help >/dev/null || exit 70\nset -eu\numask 077\nulimit -c 0\n"
          "export CUDA_VISIBLE_DEVICES='' OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1\n")
    eq(kind+" header",request.startswith(head.encode('ascii')),True)
    eq(kind+" LF",b"\r" in request,False)
    parts=shlex.split(request[len(head):].decode("ascii"),posix=True)
    eq(kind+" command",parts[:3]+parts[4:],["builtin","printf","%s\\n","|","/usr/bin/python3","-IBS","-"])
    body=parts[3]+"\n"
    eq(kind+" original",body.startswith(source.decode("ascii").replace("\r\n","\n").rstrip()+"\n\nraise SystemExit("),True)
    return body
def main(own,plan,passfile,contract_sha,wire_sha,note_sha):
    load(Path(__file__),own)
    load(H/"PLAN_CONTACT_08.md",plan)
    lines=load(H/"CLAIMS_PLAN_CONTACT_08.txt",passfile).decode("utf-8-sig").splitlines()
    eq('plan',(lines[-1],"draft sha256 after fill: "+plan in lines),("RESULT: PASS",True))
    src=load(H/"software_241.py","e216f6a2bc6a0bb8f1f8c0b3df062ba4f2e593fea5ab753fbfc10a54169f14f5")
    admin=load(H/"admin_receipt_241.py.in","2ca6e0885f170652890647d73729bd40cbe127485ec525409230f0a6c4f06c26")
    load(H/"pack_contact.py","eae2b2537aada0487c93bc46da951d7440662795d78bae199eeaa050cb89d034")
    review=runpy.run_path(str(H/"pack_contact.py"))["check_return"]
    contract=json.loads(load(H/"INSTALL_CONTRACT_08.json",contract_sha))
    wire=load(H/"INSTALL_08_241.sh",wire_sha)
    note=load(H/"ADMIN_CONTACT_241.sh.in",note_sha)
    eq("bound inputs",(contract["wire_sha256"],contract["wire_bytes"],contract["administrative_template"]["sha256"]),(wire_sha,len(wire),note_sha))
    eq("no appointment",[contract[k] for k in ("authorization","dispatch","wrapper_ticket","wrapper_program","site_check","active_binding","current_signature","production")],[None]*8)
    eq("destination",contract["destination"],FS("").top)
    body=parse(wire,src,"software")
    payload=ast.literal_eval(ast.parse(body).body[-1].exc.args[0].args[0])
    eq("frame",sha(base64.b64decode(payload,validate=True)),"ebd0c30200e1f627bf018c07ab2c788bc11ff478a1827edc29462ce59f748116")
    eq("returned digest",contract["archive_sha256"],"ebd0c30200e1f627bf018c07ab2c788bc11ff478a1827edc29462ce59f748116")
    expected={p:item["sha256"] for p,item in json.loads(load(H.parent/"SOFTWARE_08.json","2a0d39219edf823ba9c6d0042a84881b1ada759f38c05568b1943aa53472a7d4"))["members"].items()}
    fs=FS("valid")
    result=run(body,fs)
    if result[0]!=0:print("raw stand-in",result)
    eq("positive exit",result[0],0)
    eq("directories",fs.dirs,[fs.top,fs.top+"/wfledger"])
    eq("16 exclusive writes and 16 exact reads",(len(fs.writes),len(fs.reads),sorted(fs.writes)==sorted(fs.reads)),(16,16,True))
    versions={p[len(fs.top)+1:]:sha(b) for p,b in fs.blocks.items()}
    eq("installed version set",versions==expected,True)
    eq("only new directories",(set(fs.listed),len(fs.listed)),({fs.top,fs.top+"/wfledger"},2))
    eq("no others or open handles",(fs.badops,fs.fd),([],{}))
    stamp=sha(json.dumps(versions,sort_keys=True,separators=(",",":")).encode('ascii'))
    eq("readback",stamp,contract["tree_sha256"])
    eq("literal receipt",result,(0,("SOFTWARE08 VERIFIED 16 ebd0c30200e1f627bf018c07ab2c788bc11ff478a1827edc29462ce59f748116 "+stamp+"\n").encode("ascii"),b""))
    bad=body.replace(payload[:56].decode(),("B" if payload[0]==65 else "A")+payload[1:56].decode(),1)
    eq("one modified transport character",sum(x!=y for x,y in zip(bad,body)),1)
    for case,rc in (("host",71),("user",71),("gpu",71),("frame",72),("parent",73),("space",73),("occupied",74),("write",75),("link",75),("corrupt",76),("extra",76)):
        f=FS(case)
        got=run(bad if case=="frame" else body,f)
        eq(case,got,(rc,b"",("SOFTWARE08 STOP %d\n"%rc).encode()))
        if rc<=74:eq(case+" no change",(f.writes,f.dirs,f.reads),([],[],[]))
        else:eq(case+" preserved",bool(f.blocks) and f.dirs==[f.top,f.top+"/wfledger"],True)
        eq(case+" scope",f.badops,[])
    ok=(wire,0,0,result[1],result[2])
    eq("receipt",review(contract,*ok),True)
    for i,v in enumerate((wire+b" ",9,9,result[1]+b" ",b"diagnostic")):
        variant=list(ok)
        variant[i]=v
        eq(("other wire","nonzero site","nonzero wrapper","extra stdout","extra stderr")[i],review(contract,*variant),False)
    empty=parse(note,admin,"administrative")
    f=FS("blank")
    eq("blocked by default",run(empty,f),(81,b"",b""))
    eq("no file in empty state",(f.reads,f.writes,f.dirs),([],[],[]))
    eq("administrative bindings",contract["administrative_template"]["sources"],[])
    fake_file="/virtual/test_receipt"
    mock=b"PC TEST VERSION\n"
    for wanted,rc in ((sha(mock),0),("0"*64,82)):
        f=FS("receipt")
        f.blocks[fake_file]=mock
        f.modes[fake_file]=0o600
        stub=empty.replace("RECEIPTS = ()","RECEIPTS = "+repr((("C2_MAP_NOTE",fake_file,wanted),)),1)
        eq("fictional version "+str(rc),run(stub,f),(rc,b"ADMIN VERSION MATCH 1\n" if rc==0 else b"",b""))
        eq("one fake note only",(f.reads,f.writes,f.dirs),([fake_file],[],[]))
    for n,h in [("INSTALL_08_241.sh",wire_sha),("ADMIN_CONTACT_241.sh.in",note_sha),("INSTALL_CONTRACT_08.json",contract_sha),("pack_contact.py","eae2b2537aada0487c93bc46da951d7440662795d78bae199eeaa050cb89d034")]:
        load(H/n,h)
    load(Path(__file__),own)
    print("INSTALL CONTACT PC PASS")
if __name__=="__main__":main(*sys.argv[1:])
