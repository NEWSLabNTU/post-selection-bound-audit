"""PC command index for the administrative and in-memory handoff 29Q items 225..255. Never import or execute a scanned source."""
from pathlib import Path
import ast,re,hashlib,json
P=Path(__file__).resolve().parent
T=P.parents[7]
pins={"records/shell_q.json":"acf88e9adb25aec58b8c784aafe4bccff93e55b7ed1f20d0c6e93a8e32713bc4","records/calls_q.json":"3c7c9fcfc17e24a9d3e966b644b45df48912c76bd63ac110f43ca30e60fd8c42","records/roles_q1.json":"86f8f1accb78d34bacfe536b0684fedaf182db8c9d6e1011fc8bd8fa7cb8a2d2","records/roles_q2.json":"8a12112f83125c600da37b87ec219ed51af076dec2f692e82540fd0387daae48"}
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

text=read('records/shell_q.json')
ops=read('records/calls_q.json')
roles=read('records/roles_q1.json')+read('records/roles_q2.json')
eq('contiguous command journal',[v[0] for v in ops],list(range(225,256)))
eq('original exits',[v[2] for v in ops],[0]*31)
eq('premises, background, tools',len(roles),69)
for k,s in text.items():scan(k,s)
for i,s,_ in ops:scan(i,s)
base=P.relative_to(T).as_posix()+'/'
names=[]
for role,f,pin in roles:
    if not f.startswith(base):continue
    d=(T/f).read_bytes()
    name=f[len(base):]
    eq(name,hashlib.sha256(d).hexdigest(),pin)
    if f.endswith(('.py','.py.in')):
        ast_scan(name,d,0)
        names.append(name)
eq('29Q local sources',sorted(names),sorted(['zero_q.py','binding_q.py','observe_q.py.in','observe_pid_q.py.in','pid_q.py','static_q.py']))
a=(P/'observe_q.py.in').read_bytes().splitlines()
b=(P/'observe_pid_q.py.in').read_bytes().splitlines()
eq('draft before review affected line',[i for i,(x,y) in enumerate(zip(a,b,strict=True),1) if x!=y],[8])
print('Own Codex journal, PowerShell calls 225..235 previous handoff and 236..255 this handoff. Named file substitute for literal bodies.')
print('No OS tracing. No imported target, simulation or server access. Tail: journal, scanner, handoff, gate and readback.')
