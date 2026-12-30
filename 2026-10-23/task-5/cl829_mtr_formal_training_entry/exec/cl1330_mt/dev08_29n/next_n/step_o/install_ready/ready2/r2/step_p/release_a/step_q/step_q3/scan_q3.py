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
b=(D/'records/calls_q3.json').read_bytes()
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
            record(str(Path(L['here']).parent/k) if i==1 else local(k),i,'A')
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
    for m in re.finditer(r"'(cl\d[\w._/\\-]*|cl_[\w._/\\-]+)'",cmd):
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
for i in (652,654,657,659,665):
    path=T/r[str(i)]
    src=path.read_text('utf-8-sig')
    for node in ast.walk(ast.parse(src)):
        if isinstance(node,ast.Call):
            n=ast.unparse(node.func)
            if n in ('exec','compile','eval','runpy.run_path','subprocess.run','os.remove','os.unlink','os.system') or n.endswith(('.open','.write_bytes','.write_text','.unlink','.mkdir','.remove','.replace','.rename','.rmdir','.rglob','.glob')):
                print('PY REVIEW',i,node.lineno,ast.unparse(node)[:160])
for j,line in enumerate((T/r['658']).read_text('ascii').splitlines(),1):
    if re.search(r'os\.|exec |import |nvidia-smi|ulimit|export |stdout|/dev/',line):
        print('CANDIDATE TEXT ONLY',j,line)
print('MANUAL 7 creates new copy of launcher. 17 calls original document gate. 19 uses mock OS for Python body only. Never ran either shell request.')
mark([5],17,'X')
mark([658],19,'M')
print('M = isolated in-memory test only. Historical SSH #12861 2026-12-29 22:38:16..19 +08:00')
for key in (7556,7557,7558,7559,7533):
    buf=(T/r[str(key)]).read_bytes()
    lines=buf.splitlines()
    print('HISTORICAL INPUT',r[str(key)],'lines',('1-'+str(len(lines))) if lines else 'empty (0 lines)','bytes',len(buf))
    mark([key],28,'R')
for key in (652,654,657,659,665,658,661,663):
    mark([key],28,'R')
print('Tool step 28 supplements the captured calls with this scanner readback. No underlying trace of OS, libraries, prebound gate sibling lookups, or edits in memory.')
roles={}
for label,items in L['roles'].items():
    for key in items:roles.setdefault(r[str(key)],[]).append(label)
tools={r[str(i)] for i in L['tools']}
with (D/'records/premises_q3.tsv').open('x',encoding='utf-8',newline='') as f:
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
for i in (661,663):
    raw=(T/r[str(i)]).read_bytes()
    fmt='utf-16' if raw.startswith((b'\xff\xfe',b'\xfe\xff')) else 'utf-8-sig'
    lines=raw.decode(fmt).splitlines()
    print('READBACK',i,'lines',len(lines))
    for j,v in enumerate(lines,1):
        if v.startswith(('claims: ','flags: ','RESULT: ','LOCAL SOFTWARE ONLY','only named edits','stored request compared','original 73 sites')):
            print(i,j,v)
    if i==663:
        for pre in ('POS complete frame','NEG changed threshold','NEG 73 ','Q3 handles closed','stat sequence ','open sequence '):
            nums=[n for n,t in enumerate(lines,1) if t.startswith(pre)]
            print('COVERAGE',pre,'count',len(nums),'lines',nums)
ck('ledger stable',sha((D/'records/calls_q3.json').read_bytes()),sys.argv[2])
self_pin()
print('SCAN COMPLETE')
