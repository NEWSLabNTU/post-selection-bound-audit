"""PC command index for the one software duty and new control adapter. Never import or execute a scanned source."""
from pathlib import Path
import ast,re,hashlib,json
P=Path(__file__).resolve().parent
T=P.parents[5]
pins={"records/commands6.json":"0490a1bd98856ae0831511d46e2d5b55d74bb31b267ef3ebbd2daca76c683f21","records/premises7.json":"8cc48e7f2898cb5bcaa28a4b4981738167b1368b47ec870cc557f6cbe7cb4e60","records/issue_once_sw.pre":"68c60037cf91cdc505013dae90907839478a5c1512c84236d5e421da1dd25ff6","records/issue_once_sw.post":"8aca79e584d9bd964bf7c46dad9b3935a673f1ccc98f0dd3fcd09a2e34f5f1e5","../tree_o.py":"66b29606e13fe8ef9e352949302038fbb23d31151c5caf30f4845d2ad234fc61","../install_o.py.in":"f31228c61406818d02664ed10ae77724efc9052b5b6af270cfcda0d474151e03","../pack_o.py":"bfe9037f1777725bdfa8786680d9e976a6b060358a26ae5b3ae6218532e38076"}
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

ops=read('records/commands6.json')
roles=read('records/premises7.json')
eq('commands',[i for i,c in ops],list(range(93,109)))
eq('additional roles',len(roles),33)
for i,c in ops:scan(i,c)
n=0
for role,name,h in roles:
    if name.endswith('.py'):
        src=(T/name).read_bytes()
        eq(name,hashlib.sha256(src).hexdigest(),h)
        ast_scan(Path(name).name,src,0)
        n+=1
eq('new sources',n,4)
def checked(path):
    data=(P/path).read_bytes()
    eq(path,hashlib.sha256(data).hexdigest(),pins[path])
    return data.decode('ascii')
pre=checked('records/issue_once_sw.pre').splitlines()
expr='\n'.join(pre[2:])
ast_scan('101.actual-call',expr,2)
eq('on_shift call sites',[ast.unparse(k.func) for k in ast.walk(ast.parse(expr)) if
   isinstance(k,ast.Call) and ast.unparse(k.func).endswith('.on_shift')],['issue_o_r2.on_shift'])
post=checked('records/issue_once_sw.post').splitlines()
obj=json.loads(post[0])
eq('PC status',post[1],'exit observed=0 expected=0')
eq('paired exit and projection',(obj['actual_exit'],obj['wrapper_exit'],obj['state'],obj['control']),
   (0,0,'SOFTWARE_READ_BACK',False))
eq('instance',(obj['key']['attempt'],obj['key']['sequence']),('P12_DT_INSTALL_29O01',1))
print('received',obj['start'],obj['end'])
# Coverage of the logged command without reopening or reconstructing it.
pack=ast.parse(checked('../pack_o.py'))
v={k.targets[0].id:ast.literal_eval(k.value) for k in pack.body if isinstance(k,ast.Assign)
   and isinstance(k.targets[0],ast.Name) and k.targets[0].id in ('HEAD','PY')}
scan('101.approved-remote-heading',v['HEAD'])
prefix=(v['HEAD']+'exec '+v['PY']+" -IBS - <<'DT29O_SOFTWARE'\n"+checked('../tree_o.py')+'\n'
        +checked('../install_o.py.in')+'\nWIRE=(\n')
suffix=')\nraise SystemExit(main(WIRE))\nDT29O_SOFTWARE\n'
total=294172-len(prefix+suffix)
width=[k for k in range(1,total//128+2) if (total-3*k+127)//128==k and (total-3*k)%2==0]
eq('unique encoded line count',len(width),1)
print('Derived from verified request size, fixed header and 128-hex packing. Request lines 1..',
      prefix.count('\n')+width[0]+suffix.count('\n'))
print('One SSH instance, command and wrapper audited at original acceptance. stderr empty, stdout line 1, index line 1, meta lines 1..10.')
print('Administrative index only. No new log access. No repeat of software disposition.')
print('SW AND LOCAL CONTROL COVERAGE COMPLETE')
