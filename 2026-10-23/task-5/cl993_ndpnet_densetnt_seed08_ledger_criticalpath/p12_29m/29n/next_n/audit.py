"""29N. Scan the recorded Codex operations and ordinary new sources without executing any scanned file."""
import ast, json, re, collections
from pathlib import Path
from hashlib import sha256
D=Path(__file__).resolve().parent
N=D.parent
T=D.parents[3]
pins={"records/shell.json":"db277acd3fe37e40b647ecff63c3ffa9618e057eb3aa86179ebc644a6bd0c008","records/ops1.json":"880ee4a3cb2f1c244134e1ba9098c38374c4162cc788089199d3d81f4150c6fe","records/ops2.json":"8d8a3f33bbeba73126746939f6809889bbb6153e6f58ae73c6763fdec4202a73","records/ops3.json":"8364a1dc2fb667298405173898c648d1dae4303b9e0425fb840ba69dffbe83f5","records/ops4.json":"5d60aa18bd48b36c70b536e207f6bbc8518560570a3e1238e979599556c7ce27","records/ops5.json":"eb9b6d5b3c97807438e44337d8bd229efc23ea15a0ea907eca606f94d9cb3ee7","records/ops6.json":"2f9bac3268ae2466a9a16ea00e1168f1e9c94b6cb0078e72f835544c863d7c33","records/ops7.json":"a2c73554f768141e246a584efeaab29dbfc28a3aaff62b6b4bca73934bf02810","records/ops8.json":"8a1fb70b4b40bbba3e28399b48c9cbad78f94c70bba437303ae7341ab4a68df4","records/roles1.json":"f2db870d1379472cda8f83c0cbcff28aa84fdedadeb61b0716f96039c1768373","records/roles2.json":"31b608f6e8513b7f2b92b01acaaf89240d54d833e0cc5d2111097b8d0da0c59f","records/roles3.json":"4aad91c531ce5959c78e9f23ab43c5d4ce85c666855bdb54770d3e679b3b662c","records/roles4.json":"e97b4154f50260922649f7441e21978fb98015bbe538b03063fc27d86769876f","records/roles5.json":"46d56f8992ddd0feaca803d69e4a6d2259dd1b3a4487e8990d2480456d8a6f5c","records/roles6.json":"02f089091807cc841382269cfc0843be5be2a057cab3361133c09f7cd9b54b28","records/roles7.json":"a2c9fc04274d0bf288da6fd7ee4600c72ead101614eda861e559d8358d674fa6"}
def eq(key,a,b):
    print(key,'observed=',a,'expected=',b,flush=True)
    if a!=b: raise ValueError(key)
def load(k):
    buf=(D/k).read_bytes()
    eq(k,sha256(buf).hexdigest(),pins[k])
    return json.loads(buf)
shell=load('records/shell.json')
def group(t,n):
    return [r for i in range(1,n+1) for r in load(f'records/{t}{i}.json')]
ops=group('ops',8)
roles=group('roles',7)
eq('sequence',[i for i,t,c in ops],list(range(1,182)))
eq('row count',len(roles),336)
tags={'工具','背景',*(f'前提{i}' for i in range(1,6))}
eq('untagged',[(j,t) for j,(t,*_) in enumerate(roles) if t not in tags]+[(i,t) for i,t,c in ops if t not in tags],[])
print('Role counts',collections.Counter(t for t,p,h in roles))
eq('exclusive writer','::CreateNew' in shell['[writer]'],True)
eq('wrapper referenced only',[i for i,t,c in ops if 'ssh_log.py' in c],[12,13,28])
eq('listing',[i for i,t,c in ops if re.search('(?i)Get-ChildItem',c)],[89,90,91,93,94,107,108,110,112,121])
eq('recursive listing',[i for i,t,c in ops if re.search('(?i)-Recurse',c)],[110])
rules=r"(?i)(?<![\w-])(?:rm|del|rd|erase|rmdir|unlink|mv|move|cp|copy|ren|rename|remove-item|move-item|copy-item|set-content|clear-content|out-file|rename-item|set-acl|icacls|chmod|chown|sudo|taskkill|stop-process|kill|pkill|shutdown|start-process|ssh|sftp|scp|rsync|curl|wget|invoke-webrequest|invoke-restmethod|invoke-command|invoke-expression|git\s+(?:clean|reset|push|restore|revert|checkout)|-force)(?![\w-])|::(?:delete|move|copy|writeall\w+|replace)\s*\(|(?<![0-9])>>?"
def scan(i,c):
    for m in re.finditer(rules,c):
        print('raw shell hit',i,m.start(),repr(m.group(0)))
    for m in re.finditer(r'(?i)(?:Get-ChildItem|-Recurse|Get-Acl|Set-Acl|ssh_log\.py|Invoke-DenseMLocal)',c):
        print('context',i,m.start(),m.group(0))
for i,c in shell.items(): scan(i,c)
for i,t,c in ops: scan(i,c)
first=roles[:134]
prefix=N.relative_to(T).as_posix()+'/'
eq('named 29N',len(set(p for t,p,h in first if p.startswith(prefix) and re.fullmatch('[a-f0-9]{64}',h))),134)
eq('relative only',all('..' not in Path(p).parts and not Path(p).is_absolute() for t,p,h in first),True)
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
checked=[]
for t,p,h in first:
    name=p[len(prefix):]
    src=name.endswith(('.py','.ps1','.sh'))
    if not src and name not in {'next_n/SOFTWARE.tsv','next_n/records/bundle.post'}: continue
    data=(T/p).read_bytes()
    eq(name,sha256(data).hexdigest(),h)
    text=data.decode('utf-8-sig')
    if src: checked.append(name)
    if name.endswith('.py'): ast_scan(name,text,0)
    elif name.endswith('.ps1'): scan(name,text)
    elif name.endswith('.sh'):
        lines=text.splitlines()
        eq('here document',lines[-1],'DENSE_29N_ADMIN_ONLY')
        scan(name,'\n'.join(lines[:4]))
        ast_scan(name,'\n'.join(lines[4:-1]),4)
    elif name.endswith('bundle.post'):
        emitted=[s[2:] for s in text.splitlines() if s.startswith('S\t')]
    elif name.endswith('SOFTWARE.tsv'): public=text.splitlines()
eq('sources',len(checked),41)
eq('bundle same rows',emitted==public,True)
eq('count, bytes',(len(public),sum(int(row.split('\t')[1]) for row in public)),(56,418877))
print('Origin: Codex visible command strings, writer bodies referenced by own file. Prefixes in shell.json. Index and SHA in roles. No raw log reopen, no tracing native code. Inspect printed hits in context separately.')
print('29N INDEX AND SCAN COMPLETE')
