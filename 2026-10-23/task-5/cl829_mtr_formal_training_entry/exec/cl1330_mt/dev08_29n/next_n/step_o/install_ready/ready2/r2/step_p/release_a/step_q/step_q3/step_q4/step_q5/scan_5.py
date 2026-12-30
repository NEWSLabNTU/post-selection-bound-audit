from pathlib import Path
import hashlib, re, sys
D=Path(__file__).resolve().parent
T=Path(r"D:\Codex\2026-10-23\task-5")
def sha(data):
    return hashlib.sha256(data).hexdigest()
def ck(key,obs,want):
    print(key,'observed=',obs,'expected=',want,flush=True)
    if obs != want:
        raise SystemExit(1)
def pin(i):
    name,want=P[str(i)]
    file=T/name
    ck(f'C{i} file {name}',file.is_file(),True)
    raw=file.read_bytes()
    ck(f'C{i} hash',sha(raw),want)
    return raw
def self_pin():
    ck('script',sha(Path(__file__).read_bytes()),sys.argv[1])
def ticket(doc,receipt):
    proof=pin(receipt).decode('utf-8-sig').splitlines()
    ck('last',proof[-1],'RESULT: PASS')
    raw=pin(doc)
    ck('filled',[x for x in proof if x.startswith('draft sha256 after fill: ')],['draft sha256 after fill: '+sha(raw)])
    return raw.decode('utf-8-sig').splitlines()
import json,csv,ast
self_pin()
b=(D/'records/calls_5.json').read_bytes()
ck('log SHA',sha(b),sys.argv[2])
L=json.loads(b)
print('SOURCE',L['source'])
print('COVERAGE',len(L['events']))
allpaths={}
r=L['references']
def record(p,position,op):
    s=p.replace('/','\\')
    allpaths.setdefault(s,set()).add(str(position)+op)
def local(k):
    return L['here']+'\\'+k.replace('/','\\')
def mark(keys,i,flag):
    for key in keys:
        record(r[str(key)],i,flag)
verb=re.compile(r'(?i)(?:^|[\n|;&])\s*(?:rm|rmdir|del|rd|remove-item|move-item|mv|copy-item|cp|set-content|add-content|out-file|tee-object|clear-content|start-process|stop-process|taskkill|kill|sudo|ssh|scp|rsync|ssh.exe|git\s+(?:push|clean|reset|restore)|format-volume|invoke-expression|invoke-command|bash|sh|curl|wget)(?=[\s;]|$)|(?<![0-9])>{1,2}(?!&1)')
remote=[]
hits=0
for i,e in enumerate(L['events'],1):
    if 'add' in e:
        for k in e['add']:
            record(str(Path(L['intake_dir'])/k) if i==1 else local(k),i,'A')
        print('ADD',i,e['add'])
        continue
    cmd=e['cmd']
    print('recorded exit',i,'observed=',e.get('exit'),'expected=',0,'STOP' if e.get('exit')!=0 else '')
    print('OP',i,cmd.split()[0],e.get('tag','-'))
    flags=verb.findall(cmd)
    if flags:
        hits+=1
        print('SHELL REVIEW',i,repr(flags),cmd.splitlines()[0])
    if re.search(r'(?im)(?:^|\|\s*|\n)\s*(?:ssh(?:\.exe)?|scp|rsync)\b|ssh_log\.py\s+\d',cmd):
        remote.append(i)
    for m in re.finditer(r"'(cl[\w._/\\-]+\.[\w]+)'",cmd):
        f=m[1]
        if cmd[:m.start()].endswith('Tee-Object -FilePath '):
            mode='W'
        elif cmd[:m.start()].endswith('python -B -X utf8 '):
            mode='X'
        elif cmd[:m.start()].endswith('Get-ChildItem -LiteralPath '):
            mode='D'
        else:mode='R'
        record(f,i,mode)
    mark(L['fixed'].get(str(i),[]),i,'R')
    mark(L['writes'].get(str(i),[]),i,'W')
print('SHELL REVIEW COUNT',hits)
ck('server command heads',remote,[])
print('COVERAGE R source, X executed, A added, D immediate software names, W new outputs. Fixed reads from named script lists. No external service or original data call.')
inspected=L['inspect']
for k in inspected:
    src=(T/r[str(k)]).read_text('utf-8-sig')
    for node in ast.walk(ast.parse(src)):
        if isinstance(node,ast.Call):
            n=ast.unparse(node.func)
            if n in ('exec','compile','eval','subprocess.run','os.remove','os.unlink','os.system') or n.endswith(('.open','.write_bytes','.write_text','.unlink','.mkdir','.remove','.replace','.rename','.rmdir','.rglob','.glob','.write','.writestr')):
                print('PY REVIEW',k,node.lineno,ast.unparse(node)[:135])
for i,items in L['executed'].items():mark(items,int(i),'X')
print('No OS tracing of libraries, memory edits or the approved gate internal lookups. Only submitted commands, additions and listed fixed inputs.')
print('SCAN itself and its new records and final document gate are tail actions. See handoff for those.')
def logtext(k):
    raw=(T/r[str(k)]).read_bytes()
    fmt='utf-16' if raw.startswith((b'\xff\xfe',b'\xfe\xff')) else 'utf-8-sig'
    return raw.decode(fmt).splitlines()
for k in L['outcomes']:
    lines=logtext(k)
    print('READBACK',k,'lines',len(lines))
    for j,l in enumerate(lines,1):
        if l.startswith(('claims: ','flags: ','RESULT: ','POS ','NEG ','Traceback','TypeError:','saved contact','original methods','unchanged except','same original fixtures','RETURNED META','LOCAL TIME','SAVED ','readback','static release only','unchanged receiver','request full SHA','actual and predicted','empty stderr','CONSUMER','program stable','same gate','same original','script observed=')):
            print('OBSERVED',k,j,l[:305])
    for p in ('POS ','NEG ','no writer ','no original record ','RESULT: PASS','cl131'):
        print('COUNT',k,p,sum(l.startswith(p) for l in lines))
if L['case']=='rb':
    print('Only the saved #12867 accepted in this dispatch. Server-observation interval from logged meta and return. No new remote command.')
    for k in (780,790,791,792):
        print('ADMIN',k,r[str(k)],'line span','1-'+str(len(logtext(k))) if k!=792 else 'empty')
    print('ORIGINAL COMMAND BASIS',logtext(730)[4])
    print('PC scope does not re-attest initiating shell arguments or measure external exit.')
    print('C782 is the direct coordinator return transcribed in this session.')
else:
    for k in (748,749):
        for j,l in enumerate(logtext(k),1):
            if l.startswith(('def anchor_4','def approved_4','def _context_snapshot','class Entry4','    def on_event','    def before_write','def change_source','    require(type(source)','    require(digest_now','    return source, canon')):
                print('CURRENT',k,j,l)
    print('INTERFACE',logtext(758)[0])
    print('Original failure retained, no reclassification. No live or archived remote readings for this fix.')
print('TAIL READS',inspected,L['outcomes'],L['tail'])
mark([*inspected,*L['outcomes'],*L['tail']],len(L['events'])+3,'R')
roles={}
for label,items in L['roles'].items():
    for key in items:roles.setdefault(r[str(key)].replace('/','\\'),[]).append(label)
tools={r[str(i)].replace('/','\\') for i in L['tools']}
with (D/'records/premises_5.tsv').open('x',encoding='utf-8',newline='') as f:
    w=csv.writer(f,delimiter='\t',lineterminator='\n')
    w.writerow(['类别','交接节号或用途','路径（T5）','操作序号与动作'])
    for p,actions in sorted(allpaths.items()):
        role,desc='背景','定位或已有说明，未用作结论'
        if p in roles:
            role,desc='前提','若不同，需重审第'+'、'.join(roles[p])+'节'
        elif p in tools:
            role,desc='工具','原证定位、版本核验或文证工具'
        elif any(x.endswith('D') for x in actions):
            desc='背景，限本岗第一层程序名'
        w.writerow([role,desc,p,' '.join(sorted(actions,key=lambda x:int(x[:-1])))])
print('PREMISE ROWS',len(allpaths))
print('UNREFERENCED PREMISE PATHS',sorted(set(roles)-set(allpaths)))
ck('record unchanged',sha((D/'records/calls_5.json').read_bytes()),sys.argv[2])
self_pin()
print('SCAN COMPLETE')
