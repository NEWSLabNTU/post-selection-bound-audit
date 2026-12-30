"""PC command index for the administrative and in-memory handoff since 109. Never import or execute a scanned source."""
from pathlib import Path
import ast,re,hashlib,json
P=Path(__file__).resolve().parent
T=P.parents[5]
pins={"records/callsA.json":"30937037be06a32ce0ae0642d5ccd02ae84d5fec0a1a721925326e6e5b38032f","records/callsB.json":"a23a73bc4fa235de9280731b0a3071d8a256e6c5d2eb0a24b1b88382f2e6f812","records/callsC.json":"15a96dc9700c0b14c2176465c48006c656cd97a912cb4906f30e100f70095352","records/basisA.json":"6e8995a8bde433f995d224974ce872eb74172ef4ee6db718012f69d3d306568e","records/basisB.json":"0c503102f477c4d42726fe860373fad7647977ade9643abf393ac9d2eab0f248","records/basisC.json":"dfb5ed988e2c69a8f5b6522bfb8589cda26887cfaf718bc315d40b6259497e08","records/commandsBase.json":"0612d63dc48fea8ce33b45eb16e7c668208bdb79b5a03f90c4839323e277aff2"}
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

text=read('records/commandsBase.json')
ops=sum([read('records/calls'+i+'.json') for i in 'ABC'],[])
roles=sum([read('records/basis'+i+'.json') for i in 'ABC'],[])
eq('contiguous journal',[v[0] for v in ops],list(range(109,146)))
eq('role rows',len(roles),91)
for k,s in text.items():scan(k,s)
for i,s in ops:scan(i,s)
base=P.relative_to(T).as_posix()+'/'
names=[]
for role,f,pin in roles:
    if f.startswith(base) and f.endswith('.py'):
        source=(T/f).read_bytes()
        eq(f[len(base):],hashlib.sha256(source).hexdigest(),pin)
        ast_scan(f[len(base):],source,0)
        names.append(f[len(base):])
eq('reviewed ready2 scripts',sorted(names),sorted(['step_ready.py','prefix_only.py','dense_ready.py',
   'verify_delta.py','startup_room.py','verify_room.py','diagnose_room.py']))
print('Journal 109..145. New source bodies reside in named files. Partial representational shell index, not OS tracing.')
print('141 first startup example stop, 144 arithmetic diagnostic. No script under review is invoked by the scanner.')
print('Tail: immutable inventory segments, scan and outputs, ordinary stop handoff, adjacent claims and gate readback.')
