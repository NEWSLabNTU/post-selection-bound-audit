"""Review exactly the proposed source with private fixtures. No real Linux I/O."""
import ast
import errno
from hashlib import sha256
from pathlib import Path
import re
from types import SimpleNamespace as NS
from collections import Counter

ROOT=Path(__file__).resolve().parent
ORIG=ROOT.parents[3]/"cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/P06_CAPACITY_29N.sh"
def check(k,v,w):
    print(k,"observed",v,"expected",w)
    if v!=w: raise AssertionError(k)

def load(path,digest):
    b=path.read_bytes()
    check(path.name,sha256(b).hexdigest(),digest)
    return b.decode('utf8').splitlines()

old=load(ORIG,'35daa79d3e2c82f64a0ca081423e09e2d796bc02ef62b87aee3800a3850a3d45')
now=load(ROOT/'P06_EXTRA_REASON_29N.sh','60081f7edc50259d5e3d17bc9529cf7fe0b91102771a1d68496ae07912ac22db')
check("shell and end",(now[:3],now[-1]),(old[:3],old[-1]))
check("one end",now.count(now[-1]),1)
def tree(lines):
    return ast.parse('\n'.join(lines[3:-1]))
def core(nodes):
    return {a.name if isinstance(a,ast.FunctionDef) else "PARENTS":ast.dump(a)
            for a in nodes.body if (isinstance(a,ast.FunctionDef) and a.name in ('local_mounts','candidates'))
            or (isinstance(a,ast.Assign) and isinstance(a.targets[0],ast.Name) and a.targets[0].id=='PARENTS')}
root=tree(now)
check("filter and parent AST",core(root)==core(tree(old)) and len(core(root))==3,True)
check("no unexpected os calls",sorted({n.attr for n in ast.walk(root) if isinstance(n,ast.Attribute)
    and isinstance(n.value,ast.Name) and n.value.id=='os' and isinstance(n.ctx,ast.Load)
    and not n.attr.isupper()}),
    sorted("open close access major minor fstat fstatvfs getuid geteuid uname".split()))
check("plain reader", [a.args[0].value for a in ast.walk(root) if isinstance(a,ast.Call)
    and isinstance(a.func,ast.Name) and a.func.id=="open"],["/proc/self/mountinfo"])
check("current uid", 'pwd.getpwuid(os.geteuid()).pw_name=="thsxw"' in '\n'.join(now),True)
check("host", 'os.uname().nodename!="newslab-server-241"' in '\n'.join(now),True)
compile(root,"<parse>","exec")
ns=dict(re=re,Counter=Counter,errno=errno)
root.body=[n for n in root.body if isinstance(n,(ast.Assign,ast.FunctionDef))]
exec(compile(root,"<methods>","exec"),ns)

def line(n,p):
    return "11 9 "+n+" / "+p+" rw - ext4 /dev/sim0 rw\n"
base=[line("8:1","/"),line("8:2","/mnt/evo")]
extras=[line("8:3","/other/location"),line("8:4","/mnt/extra")]
class Fake:
    O_PATH=1
    O_DIRECTORY=2
    O_NOFOLLOW=4
    O_CLOEXEC=8
    X_OK=1
    W_OK=2
    ST_RDONLY=1
    def __init__(self,mode):
        self.mode=mode
        self.lookups=[]
        self.free=0
    def open(self,part,flags,dir_fd=None):
        if part not in ("/","mnt","extra","thsxw") or flags!=15:
            raise AssertionError(part)
        self.lookups.append(part)
        if self.mode=="missing":raise FileNotFoundError(errno.ENOENT,"synthetic path")
        if self.mode=="denied":raise PermissionError(errno.EACCES,"synthetic user")
        if self.mode=="io":raise OSError(errno.EIO,"synthetic device")
        return 0
    def close(self,fd):pass
    def fstat(self,fd):return NS(st_dev=1 if self.mode=="different" else 4)
    def major(self,dev):return 8
    def minor(self,dev):return dev
    def access(self,part,bit,**kw):
        if not kw["effective_ids"]:raise AssertionError
        return self.mode!="search" and not (bit==2 and self.mode=="no-write")
    def fstatvfs(self,fd):
        self.free+=1
        return NS(f_flag=int(self.mode=="readonly"), f_bavail=int(self.mode!="full"),
                  f_frsize=4096, f_files=100, f_favail=int(self.mode!="inodes"))

def collect(rows,mode):
    ns['os']=Fake(mode)
    return ns["diagnose"](rows,ns["probe"])

def expected(why):
    return dict(kind="P06_EXTRA_REASON_29N",reasons={"no_approved_anchor":1,why:1},
                historical_match=False,independent_volume=False,quota_clearance=False,
                commitment_clearance=False,authorization=False)
for mode,why,count in (
    ("space","access_and_space_only",1),("different","anchor_uncertain",0),
    ("full","no_remaining_capacity",1),("inodes","no_remaining_capacity",1),
    ("denied","permission_unknown",0),("missing","missing_or_unsafe",0),
    ("search","permission_unknown",0),("no-write","no_write_access",0),
    ("io","io_unknown",0),("readonly","vfs_unknown",2)):
    val=collect(base+extras,mode)
    check(mode,val,expected(why))
    check(mode+" volume calls",ns['os'].free,count)

for name,rows in (("too few",base+extras[:1]),("too many",base+extras+[line("8:5","/data")]),
        ("shared fixed",[base[0],line("8:1","/mnt/evo")]+extras),
        ("ambiguous fixed",base+extras+[base[1]])):
    try: collect(rows,"space")
    except ValueError: actual='HOLD'
    else:actual='passed'
    check(name,actual,'HOLD')
    check(name+" lookups",ns['os'].lookups,[])
check("no eligible anchor",collect(base+[line("8:3","/other/root"),line("8:4","/another/root")],"space")["reasons"],
      {"no_approved_anchor":2})
check("no extra calls",ns['os'].lookups,[])
print("complete")
