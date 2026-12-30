"""PC command index for the administrative and in-memory handoff 29P, from 183 to 224. Never import or execute a scanned source."""
from pathlib import Path
import ast,re,hashlib,json
P=Path(__file__).resolve().parent
T=P.parents[6]
pins={"records/console_p.json":"acf88e9adb25aec58b8c784aafe4bccff93e55b7ed1f20d0c6e93a8e32713bc4","records/calls_p.json":"905aaf3204cb3d16a2e630a97fc24e730cb78ee1c235ed94d8ac7a4a52cfe9fa","records/roles_p1.json":"886333f090d3475104c94157939ee378a67799a66e89233e2812174446fff875","records/roles_p2.json":"8cf1adeeb976708364a608e5b5000b90cc584fdcaee6719313f89c1057ec9a80"}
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

text=read('records/console_p.json')
ops=read('records/calls_p.json')
roles=read('records/roles_p1.json')+read('records/roles_p2.json')
eq('continuous local command IDs',[q[0] for q in ops],list(range(183,225)))
eq('nonzero shell exits',[(i,r) for i,_,r in ops if r],[(212,1)])
eq('roles and references',len(roles),82)
for k,s in text.items():scan(k,s)
for i,s,_ in ops:scan(i,s)
base=P.relative_to(T).as_posix()+'/'
names=[]
for role,path,pin in roles:
    if path.startswith(base):
        source=(T/path).read_bytes()
        name=path[len(base):]
        eq(name,hashlib.sha256(source).hexdigest(),pin)
        if path.endswith(('.py','.py.in')):
            ast_scan(name,source,0)
            names.append(name)
eq('29P software scan',sorted(names),sorted(['zero_p.py','port_p.py','recovery_p.py',
    'readout_p.py.in','verify_p.py','inspect_fixture.py','verify_p_r2.py']))
def lines(k):
    return (P/k).read_text('utf-8').splitlines()
a=lines('verify_p.py')
b=lines('verify_p_r2.py')
eq('same span',len(a),len(b))
eq('only changed fixture line',[i for i,(x,y) in enumerate(zip(a,b,strict=True),1) if x!=y],[189])
eq('retained old assignment',a[188],"    ctx.__dict__.update(locals())")
eq('new assignment',b[188],"    ctx.__dict__.update({key:value for key,value in locals().items() if key!='held'})")
eq('first observed failure','exit observed=1 expected=0' in lines('records/port_delta.post'),True)
obs=lines('records/fixture_r2/port_delta.post')
eq('reported comparisons before script exit',sum('observed=' in item for item in obs[:obs.index('exit observed=0 expected=0')]),40)
print('Source: this Codex PowerShell command journal. 183..195 are the earlier 29O closing tail. 196..224 are 29P.')
print('Here strings indexed by original preserved file. Console prefix, exclusive writer and pinned runner expanded separately.')
print('No OS tracing or remote calls. Tail: immutable inventories, this scanner and logs, handoff, original document gate and receipt.')
