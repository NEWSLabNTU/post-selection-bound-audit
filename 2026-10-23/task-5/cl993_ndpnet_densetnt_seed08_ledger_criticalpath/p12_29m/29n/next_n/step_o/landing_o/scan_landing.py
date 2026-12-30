"""PC command index for the current two local handoffs after the 145 cutoff. Never import or execute a scanned source."""
from pathlib import Path
import ast,re,hashlib,json
P=Path(__file__).resolve().parent
T=P.parents[5]
pins={"records/session_1.json":"9d5852281d5950eb7a4730f701a6352e9573e48dfaff596f4ae2b593c4ebb958","records/session_2.json":"1d49ed1667ffb1b01bfaafec43f05410e0d5b2a4c1d9412bbccab30649f4b480","records/session_3.json":"0703888b6325f519d1b63d37200724bd336979f7a3dfa90bc466ed89a5cdf41f","records/session_4.json":"d2143d971bee9f67c4f5795cec8d25fdc0c957aa4c8842ff234d39f3fc4df3b4","records/roles_1.json":"137b0d3ef8fe08ccd0589fb76d515ee5995e51f21b7c194be4b253c3e1538305","records/roles_2.json":"b678035fd57f691372ae42e3b42a0e1efa0e93d40a0c07e9ad435925ce2b8a69"}
def eq(k,a,b):
    print(k,'observed',a,'expected',b,flush=True)
    if type(a)!=type(b) or a!=b:raise ValueError(k)
def read(f):
    data=(P/f).read_bytes()
    eq(f,hashlib.sha256(data).hexdigest(),pins[f])
    return json.loads(data)
rules=r"(?i)(?<![\w-])(?:rm|del|rd|erase|rmdir|unlink|mv|move|cp|copy|ren|rename|remove-item|move-item|copy-item|set-content|clear-content|out-file|rename-item|set-acl|icacls|chmod|chown|sudo|taskkill|stop-process|kill|pkill|shutdown|start-process|ssh|sftp|scp|rsync|curl|wget|invoke-webrequest|invoke-restmethod|invoke-command|invoke-expression|git\s+(?:clean|reset|push|restore|revert|checkout)|-force)(?![\w-])|::(?:delete|move|copy|writeall\w+|replace)\s*\(|(?<![0-9])>>?"
def scan(i,c):
    for m in re.finditer(rules,c):
        print('raw shell hit',i,m.start(),repr(m.group(0)))
    for m in re.finditer(r'(?i)(?:Get-ChildItem|-Recurse|Get-Acl|Set-Acl|ssh_log\.py|Invoke-DenseMLocal)',c):
        print('context',i,m.start(),m.group(0))

calls=set('open unlink remove rename replace rmtree write_text write_bytes rmdir write mkdir chmod chown system exec eval send socket push connect Popen run spawn start import_module kill urlopen glob rglob iterdir listdir scandir run_path setprofile addaudithook sched_setaffinity umask dup2 supervise worker'.split())
def ast_scan(name,source,offset):
    tree=ast.parse(source)
    important=[]
    read=[]
    for node in ast.walk(tree):
        if not isinstance(node,ast.Call): continue
        f=ast.unparse(node.func)
        verb=f.rsplit('.',1)[-1]
        at=node.lineno+offset
        if verb in calls:
            flags=[ast.unparse(flag) for flag in node.args[1:2] if verb=='open']
            important.append((at,f,flags))
        if verb in {'read_text','read_bytes','exists','lstat','stat','is_file','is_dir','statvfs'}:
            read.append((at,verb))
    print('calls',name,sorted(important),'metadata/named reads',sorted(read))

ops=sum([read('records/session_%d.json'%i) for i in range(1,5)],[])
roles=sum([read('records/roles_%d.json'%i) for i in (1,2)],[])
eq('contiguous own recorded command indexes',[v[0] for v in ops],list(range(146,183)))
eq('shell return codes',[v[2] for v in ops],[0]*37)
eq('file and context rows',len(roles),85)
for n,command,exitcode in ops:
    scan(n,command)
top=P.parent.relative_to(T).as_posix()+'/'
names=[]
for role,path,pin in roles:
    if not path.startswith((top+'landing_o/',top+'junction_o/')):continue
    source=(T/path).read_bytes()
    eq(path[len(top):],hashlib.sha256(source).hexdigest(),pin)
    if path.endswith(('.py','.py.in')):
        ast_scan(path[len(top):],source,0)
        names.append(path[len(top):])
eq('scanned source count',len(names),7)
print('Scope: original keeper Codex commandExecution 146..182. Literal here-string payloads represented by named files. No target execution by this scanner.')
print('New ordinary outputs after capture: record slices, role inventories, this local scan and log, handoff and original document gate, receipt and readback only.')
