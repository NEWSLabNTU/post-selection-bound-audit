"""PC command index after the approved private citation review. Never import or execute a scanned source."""
from pathlib import Path
import ast,re,hashlib,json
P=Path(__file__).resolve().parent
T=P.parents[5]
pins={"records/commands5.json":"a4db69755bbd61756d04a6e7362288a6104985b19bd33c525f95146b17560d6a","records/premises6.json":"51978f7342deffc182f1cb4808a59b5b98197c5eadf61f2682d81e9d2dc408b4"}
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

ops=read('records/commands5.json')
roles=read('records/premises6.json')
eq('additional commands',[i for i,c in ops],list(range(79,93)))
eq('additional roles',len(roles),28)
for i,c in ops:scan(i,c)
count=0
for role,name,digest in roles:
    if not name.endswith('.py'):continue
    src=(T/name).read_bytes()
    eq(name,hashlib.sha256(src).hexdigest(),digest)
    ast_scan(Path(name).name,src,0)
    count+=1
eq('new code files',count,6)
print('Commands 79-92. Same prefix, writer and runner as prior inventory. No private material expanded.')
print('Handoff assembly, scan files and own run, final document gate and receipt readback to be appended as tool roles.')
print('REVIEW TAIL INVENTORY COMPLETE')
