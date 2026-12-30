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
b=(D/'records/calls_q.json').read_bytes()
ck('log SHA',sha(b),sys.argv[2])
L=json.loads(b)
print('SOURCE',L['source'])
print('COVERAGE',len(L['events']))
allpaths={}
r=L['references'].copy()
r['623']=L['here']+'\\'+L['events'][35]['add'][0]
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
            record(local(k),i,'A')
        print('ADD',i,e['add'])
        continue
    cmd=e['cmd']
    ck('exit '+str(i),e.get('exit'),0)
    print('OP',i,cmd.split()[0],e.get('tag','-'))
    flags=verb.findall(cmd)
    if flags:
        hits+=1
        print('SHELL REVIEW',i,repr(flags),cmd.splitlines()[0])
    if re.search(r'(?im)(?:^|\|\s*|\n)\s*(?:ssh(?:\.exe)?|scp|rsync)\b|ssh_log\.py\s+\d',cmd):
        remote.append(i)
    for m in re.finditer(r"'(cl[\w._/\\-]+)'",cmd):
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
for i in [603,605,608,616,618,620,621,622]:
    path=T/r[str(i)]
    src=path.read_text('utf-8-sig')
    for node in ast.walk(ast.parse(src)):
        if isinstance(node,ast.Call):
            n=ast.unparse(node.func)
            if n in ('exec','compile','eval','runpy.run_path','subprocess.run','os.remove','os.unlink','os.system') or n.endswith(('.open','.write_bytes','.write_text','.unlink','.mkdir','.remove','.replace','.rename','.rmdir','.rglob','.glob')):
                print('PY REVIEW',i,node.lineno,ast.unparse(node)[:160])
# Unsent request reviewed separately. It is data in the checker's isolated substitute.
for j,line in enumerate((T/r['619']).read_text('ascii').splitlines(),1):
    if re.search(r'os\.|exec |import |nvidia-smi|ulimit|export |stdout|/dev/',line):
        print('CANDIDATE ONLY',j,line)
print('Manual notes: item 16 uses nonrecursive globs for ordinary code only at cl1330_mt and its dev08_29n child. 27 writes only the same launcher bytes. 38 invokes the original document gate. 41 executes the isolated body and two PC-only module definitions. No template launched on a host.')
record(str((T/L['here']).relative_to(T)).split('\\dev08_29n')[0],16,'D')
record(str((T/L['here']).relative_to(T)).split('\\dev08_29n')[0]+'\\dev08_29n',16,'D')
for i in (620,621):mark([i],41,'X')
mark([5],38,'X')
print('Recorded premise map covers program inputs, outputs and command paths. It is not an automatic trace of imports, OS opens, gate-internal sibling lookups or the Python standard library.')
roles={}
for label,items in L['roles'].items():
    for key in items:roles.setdefault(r[str(key)],[]).append(label)
tools={r[str(i)] for i in L['tools']}
with (D/'records/repair_q/premises_q.tsv').open('x',encoding='utf-8',newline='') as f:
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
for key,pattern in [('plan',r'^claims: '),('check',r'^(?:POS |NEG |RESULT: )'),('map',r'^(?:COMPARE 06 installer |COMPARE 06 handoff |COMPARE CL131 A |COMPARE old comparison |COMPARE no extra key|RESULT: )')]:
    name={'plan':'CLAIMS_PLAN_29Q.txt','check':'records/check_q.txt','map':'records/map_q.txt'}[key]
    raw=(D/name).read_text('utf-8-sig').splitlines()
    selected=[(i+1,v) for i,v in enumerate(raw) if re.search(pattern,v)]
    print('READBACK',key,len(raw),len(selected),selected[0][0] if selected else None,selected[-1][0] if selected else None)
    if key=='plan': print(selected)
    if key=='check':
        print('TEST OUTPUT COUNTS',sum(x.startswith('POS ') for _,x in selected),sum(x.startswith('NEG ') for _,x in selected))
    if key=='map':
        for prefix in ['COMPARE 06 installer ','COMPARE 06 handoff ','COMPARE CL131 A ','COMPARE old comparison ','COMPARE no extra key']:
            print('OBSERVED',prefix,sum(x.startswith(prefix) for _,x in selected))
self_pin()
print('SCAN COMPLETE')
