"""PC receiver candidate. Invoke only under a later approval of both hashes.
Preserve the pinned wrapper's numbering and execution. Route both raw streams to
already-open exclusive files beneath the named sole-user directory before SSH.
Never run request_held.sh through the default log destination.
"""
import contextlib, datetime, hashlib, io, json, os, re, stat, subprocess, sys, types
from pathlib import Path

SELF = Path(__file__).resolve()
BASE = SELF.parent
ROOT = BASE.parents[3]
WRAPPER = ROOT / 'cl131_post_seed2_tools/phase_b/ssh_log.py'
PUBLIC = WRAPPER.parent / 'ssh_log'
SCRIPT = BASE / 'request_held.sh'
PRIVATE = ROOT / 'cl_mainline_private_20261226'
TARGET = PRIVATE / 'mtr_womd_main_held_1227'
SID = 'S-1-5-21-4228986471-1648499550-1347910456-1001'
HOST = '10.4.42.241'
WP = 'a921bbcccfaa8e6647291d72f8651666ff7786c9a075389d73f832d0a3abe3a2'
SP = '72db2c0a1841568656e1d54bc586426f6b8d0b075d47789311ed919d04d56bb3'
REF = ROOT / r'cl131_post_seed2_tools\phase_b\ssh_log\12741_10.4.42.241\stdout.txt'
RP = '8d448727bf4ea631f062a849c7bcddd85fefe8c81baf83f9b0d2fb188c2df4b7'
PS = Path(r'C:\Program Files\WindowsApps\OpenAI.CodexPrimaryRuntime.v26-1221-1159-0_26.1221.1159.0_x64__3k8sg7r9htsxt\dependencies\native\powershell\pwsh.EXE')

class Reject(Exception):
    pass
def need(ok, reason):
    if not ok:
        raise Reject(reason)
def sha(b):
    return hashlib.sha256(b).hexdigest()
def exact(path, pin):
    b = path.read_bytes()
    need(sha(b)==pin,'local-pin')
    return b

def load(path, code, name):
    m = types.ModuleType(name)
    m.__file__ = str(path)
    exec(compile(code, str(path), 'exec'), m.__dict__)
    return m
def components():
    code = exact(SCRIPT,SP)
    prefix, body = code.split(b"<<'MTR_ONLY'\n")
    need(body.endswith(b'\nMTR_ONLY\n'),'boundary')
    schema = load(SCRIPT,body[:-len(b'MTR_ONLY\n')],'held_schema')
    wrapper = load(WRAPPER,exact(WRAPPER,WP),'pinned_port')
    need(wrapper.LOG==PUBLIC,'log-root')
    return schema,wrapper

# Query only named objects. No ACL change, no listing of the custody parent.
ACL = r"""
$ErrorActionPreference='Stop'
$kind=[System.Security.Principal.SecurityIdentifier]
$me=[System.Security.Principal.WindowsIdentity]::GetCurrent().User.Value
$paths=ConvertFrom-Json -InputObject $env:HELD_EXACT_JSON
foreach($name in $paths) {
    $a=Get-Acl -LiteralPath $name
    $acl=@($a.GetAccessRules($true,$true,$kind) | ForEach-Object {
        @{'who'=$_.IdentityReference.Value; 'right'=[int]$_.FileSystemRights;
          'type'=[int]$_.AccessControlType; 'inherit'=[int]$_.InheritanceFlags;
          'prop'=[int]$_.PropagationFlags}
    })
    ConvertTo-Json -InputObject @{'me'=$me;'owner'=$a.GetOwner($kind).Value;'aces'=$acl} -Depth 5 -Compress
}
"""
def verify_acl(entry, directory):
    need(entry['me']==entry['owner']==SID,'owner')
    a = entry['aces']
    need(len(a)==1 and a[0]==dict(who=SID,right=2032127,type=0,inherit=3 if directory else 0,prop=0),'acl')
def local_private(p):
    need(p in (PRIVATE,TARGET) or TARGET in p.parents,'destination')
    st = p.lstat()
    need(not (st.st_file_attributes & stat.FILE_ATTRIBUTE_REPARSE_POINT) and
         not any(k in p.parts for k in ('..','.')) and p.resolve(strict=True)==p,'link')
    isdir = stat.S_ISDIR(st.st_mode)
    need(isdir or (stat.S_ISREG(st.st_mode) and st.st_nlink==1),'file')
    return isdir
def inspect(*paths):
    kinds = [local_private(p) for p in paths]
    r = subprocess.run([str(PS),'-NoProfile','-NonInteractive','-Command',ACL],
                       capture_output=True,check=False,env=dict(os.environ,HELD_EXACT_JSON=json.dumps(list(map(str,paths)))))
    need(r.returncode==0 and not r.stderr,'acl-tool')
    entries = [json.loads(x) for x in r.stdout.decode('utf-8-sig').splitlines() if x.strip()]
    need(len(entries)==len(kinds),'acl-count')
    for e,d in zip(entries,kinds):
        verify_acl(e,d)
    return len(entries)

class Raw:
    def __init__(self, file):
        self.file = file
        self.written = False
    def write_bytes(self, data):
        need(not self.written and type(data) is bytes,'raw')
        self.written = True
        n = self.file.write(data)
        self.file.flush()
        os.fsync(self.file.fileno())
        need(n==len(data),'short')
        return n

class NewText:
    def __init__(self, path):
        self.path = path
    def write_text(self, data, encoding):
        with self.path.open('x',encoding=encoding) as f:
            return f.write(data)

class Ticket:
    def __init__(self, location, streams):
        self.location,self.streams = location,streams
    def mkdir(self):
        self.location.mkdir()
    def __truediv__(self,name):
        if name in self.streams:
            return self.streams[name]
        need(name in ('request.txt','meta.json'),'log-member')
        return NewText(self.location/name)

class Route:
    """Only the original two write_bytes calls have a different destination."""
    def __init__(self, public, streams):
        self.public,self.streams,self.ticket = public,streams,None
    def mkdir(self, *, exist_ok):
        need(exist_ok and self.public.is_dir() and self.public.resolve()==self.public,'audit-dir')
    def iterdir(self):
        return self.public.iterdir()
    def __truediv__(self,name):
        if name=='index.jsonl':
            need(self.ticket is not None,'index')
            return self.public/name
        need(self.ticket is None and re.fullmatch(r'[0-9]{4,}_10\.4\.42\.241',name),'ordinal')
        self.ticket = Ticket(self.public/name,self.streams)
        return self.ticket

def decode(schema, raw):
    obj = schema.parse(raw)
    need(set(obj)=={'main','held'} and type(obj['main']) is str,'envelope')
    data = obj['main'].encode('ascii')
    schema.table(data)
    pairs = obj['held']
    need(type(pairs) is list and pairs and all(type(x) is list and len(x)==2 and
         all(type(y) is str for y in x) and tuple(x) in schema.ALLOWED for x in pairs),'fields')
    need(pairs==[list(x) for x in sorted(set(map(tuple,pairs)))],'list-order')
    return data,('field\tcategory\n'+''.join(a+'\t'+b+'\n' for a,b in pairs)).encode('ascii')

def prepared(folder):
    need(folder in (TARGET/'synthetic',TARGET/'handoff02'),'target')
    inspect(PRIVATE,TARGET)
    folder.mkdir()
    inspect(PRIVATE,TARGET,folder)
    return folder

def bridge(schema, wrapper, public, folder):
    need(folder in (TARGET/'synthetic',TARGET/'handoff02'),'target')
    paths = [folder/x for x in ('stdout.txt','stderr.txt')]
    names = [folder/x for x in ('MTR_F_MAIN_PRIVATE.tsv','HELD.tsv','proof.json')]
    with contextlib.ExitStack() as stack:
        handles = [stack.enter_context(p.open('xb')) for p in paths]
        streams = {p.name:Raw(f) for p,f in zip(paths,handles)}
        inspect(PRIVATE,TARGET,folder,*paths)
        route = Route(public,streams)
        wrapper.LOG = route
        saved = sys.argv
        echo,err = io.StringIO(),io.StringIO()
        try:
            sys.argv = [str(WRAPPER),HOST,'--script',str(SCRIPT),'--timeout','600']
            with contextlib.redirect_stdout(echo),contextlib.redirect_stderr(err):
                rc = wrapper.main()
        finally:
            sys.argv = saved
        need(rc==0 and route.ticket and all(s.written for s in streams.values()),'port')
    audit = route.ticket.location
    meta = json.loads((audit/'meta.json').read_bytes())
    n = meta['n']
    need(type(n) is int and n>0 and audit==public/('%04d_%s'%(n,HOST)) and
         meta['host']==HOST and meta['request_sha256']==SP,'identity')
    need((audit/'request.txt').read_bytes().replace(b'\r\n',b'\n')==exact(SCRIPT,SP),'request')
    exact(WRAPPER,WP)
    need(datetime.datetime.fromisoformat(meta['start'])<=datetime.datetime.fromisoformat(meta['end']),'time')
    inspect(PRIVATE,TARGET,folder,*paths)
    raw = exact(paths[0],meta['stdout_sha256'])
    se = exact(paths[1],meta['stderr_sha256'])
    need(not se and not err.getvalue() and type(meta['rc']) is int and meta['rc']==0,'remote')
    need(echo.getvalue()==raw.decode('ascii')+'\n[ssh_log] #%d host=%s rc=0\n'%(n,HOST),'wrapper-output')
    data,listing = decode(schema,raw)
    proof = schema.compact(dict(port=meta,reference=RP,wrapper=WP,release=schema.RELEASE,
                                main_sha256=sha(data),held_sha256=sha(listing)))+b'\n'
    with contextlib.ExitStack() as stack:
        dst = [Raw(stack.enter_context(p.open('xb'))) for p in names]
        inspect(PRIVATE,TARGET,folder,*paths,*names)
        for f,buf in zip(dst,(data,listing,proof)):
            f.write_bytes(buf)
    inspect(PRIVATE,TARGET,folder,*paths,*names)
    for p,buf in zip(names,(data,listing,proof)):
        need(p.read_bytes()==buf,'readback')
    return n

def live():
    need(len(sys.argv)==4 and sys.argv[1]=='--approved-once' and sys.argv[3]==SP,'approval')
    pin = sys.argv[2]
    exact(SELF,pin)
    need(ROOT==Path(r'D:\Codex\2026-10-23\task-5') and Path.cwd()==ROOT and
         sys.flags.isolated and sys.dont_write_bytecode,'context')
    exact(REF,RP)
    schema, wrapper = components()
    n = bridge(schema,wrapper,PUBLIC,prepared(TARGET/'handoff02'))
    exact(SELF,pin)
    print('receipt',n,'remote_rc',0,'private_readback','PASS')

if __name__=='__main__':
    try:
        live()
    except BaseException:
        print('STOP: keep first evidence. Inspect under custody only. No retry.',file=sys.stderr)
        sys.exit(1)
