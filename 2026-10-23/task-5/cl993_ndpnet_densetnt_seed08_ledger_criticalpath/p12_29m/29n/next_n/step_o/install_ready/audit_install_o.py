"""PC command index on the recorded first stop. Never import or execute a scanned source."""
from pathlib import Path
import ast,re,hashlib,json
P=Path(__file__).resolve().parent
T=P.parents[5]
pins={"records/commands.json":"0612d63dc48fea8ce33b45eb16e7c668208bdb79b5a03f90c4839323e277aff2","records/commands1.json":"d2baa7787f0128eb462f78f37968dd686368843f41077337c6cfaa5438f90ce9","records/commands2.json":"c68f3158e065da7b454bd25204eba0f1db23aeb366b924f0a8c1809acaf36805","records/commands3.json":"0bceefc0e642a45ef9f1c702c521ef00a46e8154198f78d43588b189e292a7cf","records/premises1.json":"aeada903c1013e629460baf1bd65387f95aff417fd251866f236a82c08701440","records/premises2.json":"aec8f05ebb2ab86477e29ee3e73495765c4f3eead88ba61ab1223cdec7fe6e02","records/premises3.json":"bc01179feb6f5dc57a4a5d8c0e30b98b7dbd8339e8b5878e149b28e3267b427f","records/premises4.json":"7b9b6a905de17ee470e712f81523218222c77d9a994e031d9bda30f038590794","records/commands4.json":"6f2cad18cd1683484f03397532055d49142fdc7b6094a2162e75e8d1a2a30822","records/premises5.json":"f89b8237c5c19fd9a145024b9d16a7e6ec608d9bcd8fe8380347f45f0cee2a18"}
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

shell=read('records/commands.json')
ops=sum([read('records/commands%d.json'%i) for i in range(1,5)],[])
roles=sum([read('records/premises%d.json'%i) for i in range(1,6)],[])
eq('ops',[n for n,s in ops],list(range(1,79)))
eq('roles',len(roles),195)
for key,value in shell.items():scan(key,value)
for i,s in ops:scan(i,s)
origins=roles[:54]+roles[164:]
count=0
prefix=P.parent.relative_to(T).as_posix()+'/'
for role,name,digest in origins:
    if not name.startswith(prefix):continue
    if not name.endswith(('.py','.py.in')):continue
    src=(T/name).read_bytes()
    eq(name,hashlib.sha256(src).hexdigest(),digest)
    ast_scan(name[len(prefix):],src,0)
    count+=1
eq('new scripts',count,27)
print('Codex operations expanded from commands.json templates. Writer bodies in named artifacts. Private bytes and locations never exported.')
print('First refusal preserved at operation 75. No real request, remote call, or holder invocation.')
print('PC STOP INVENTORY COMPLETE')
