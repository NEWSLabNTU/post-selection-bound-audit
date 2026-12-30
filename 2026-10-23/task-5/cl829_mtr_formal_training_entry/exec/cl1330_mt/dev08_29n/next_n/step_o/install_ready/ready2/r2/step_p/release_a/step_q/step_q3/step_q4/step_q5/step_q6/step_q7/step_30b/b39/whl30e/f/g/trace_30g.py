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
b=(D/'records/calls_30g.json').read_bytes()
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
# Current-turn transcript only. Input recorder also captures the expanded shell commands.
print('SESSION',L['session'])
record(L['session'],len(L['events'])+3,'R')
if Path(L['session']).is_file():
    active=False
    count=0
    with Path(L['session']).open('rb') as native:
        for line,blob in enumerate(native,1):
            if b'response_item' not in blob or b'function_call' not in blob and b'custom_tool_call' not in blob:continue
            try:ev=json.loads(blob)
            except ValueError:continue
            p=ev.get('payload',{})
            if not isinstance(p,dict) or p.get('type') not in ('function_call','custom_tool_call'):continue
            cmd=p.get('input') or p.get('arguments','')
            if not isinstance(cmd,str): continue
            if not active and 'intake_30g.py' in cmd:active=True
            if not active:continue
            if 'NATIVE-END-ROLE-30G' in cmd: break
            count+=1
            print('NATIVE',line,p.get('name'),p.get('call_id'),sha(cmd.encode()))
            for pattern in (r'(?i)(?:^|[\n;])\s*(?:ssh|scp|sudo|rsync|rm|mv|remove-item|move-item|kill|stop-process|start-process|invoke-command|bash|git\s+push)\s+',r'tools\.(?:exec_command|write_stdin)\('):
                for m in re.finditer(pattern,cmd):print('NATIVE REVIEW',line,cmd[m.start():m.end()+60].replace('\n',' '))
    print('NATIVE INPUTS',count)
else:
    print('native history unavailable; recorded session event log below')
for i,e in enumerate(L['events'],1):
    if 'add' in e:
        for k in e['add']:
            record(str(Path(L['intake_dir'])/k) if i in (39,41) else local(k),i,'A')
        print('ADD',i,e['add'])
        continue
    cmd=e['cmd']
    print('recorded exit',i,'observed=',e.get('exit'),'expected=',0,'INITIAL FAILURE' if e.get('exit')!=0 else 'OK')
    print('OP',i,cmd.split()[0],e.get('tag','-'))
    if i==38: print('PC CREATE ONLY',cmd)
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
record(L['session'],11,'R')
record(L['intake_dir']+'\\records',38,'W')
print('SHELL REVIEW COUNT',hits)
ck('server command heads',remote,[])
print('COVERAGE R source, X executed, A added, D immediate software names, W new outputs. Fixed reads from named script lists. No HTTPS for 30G. No cluster or study data call.')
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
        if l.startswith(('claims: ','flags: ','RESULT: ','POS ','NEG ','Traceback','TypeError:','saved contact','original methods','unchanged except','same original fixtures','RETURNED META','LOCAL TIME','SAVED ','readback','static release only','unchanged receiver','request full SHA','actual and predicted','empty stderr','CONSUMER','program stable','same gate','same original','script observed=','PASS synthetic','CANDIDATE ','candidate stable ','plan stable ','output PUBLICATION_6.json','AttributeError:', 'recorded interval', 'receipt observed', 'worker only link','script SHA','version ','code API')):
            print('OBSERVED',k,j,l[:305])
    for p in ('POS ','NEG ','no writer ','no original record ','RESULT: PASS','cl131'):
        print('COUNT',k,p,sum(l.startswith(p) for l in lines))
for k in (1137,1140,1142,1146,1148,1152,1153,1161):
    lines=logtext(k)
    print('EVIDENCE',k,'lines',len(lines),'comparisons',sum(' observed= ' in x and ' expected= ' in x for x in lines),
          'NEG',sum(x.startswith('NEG ') for x in lines))
    for i,line in enumerate(lines,1):
        if line.startswith(('projection ','exact original role','WIRE ','materialized ','TWO PC ','01_s06_f3 accepted','03_s07_f3 accepted','01_s06_f3 every other','03_s07_f3 every other','native check ','two slots','same access','mandatory count','conditional only','native check','same entries','non-authorizing','ValueError:','SyntaxError:','UnicodeError:','loader.path','PC names','Traceback','RESULT: ')):
            print('DATA',k,i,line[:450])
print('30G administrative join only. No tests, no server, no authentic log read. Only archived source and issued administrative references.')
for a,b in ((1117,1157),):
    ck('byte-preserving new authority location '+str(b),sha((T/r[str(b)]).read_bytes()),sha((T/r[str(a)]).read_bytes()))
print('Self-read and report tail are described in the handoff. Standard library, direct tooling caches and review-internal dependency reads are not traced.')
print('TAIL READS',inspected,L['outcomes'],L['tail'])
mark([*inspected,*L['outcomes'],*L['tail']],len(L['events'])+3,'R')
roles={}
for label,items in L['roles'].items():
    for key in items:roles.setdefault(r[str(key)].replace('/','\\'),[]).append(label)
tools={r[str(i)].replace('/','\\') for i in L['tools']}
with (D/'records/premises_30g.tsv').open('x',encoding='utf-8',newline='') as f:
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
ck('record unchanged',sha((D/'records/calls_30g.json').read_bytes()),sys.argv[2])
self_pin()
print('SCAN COMPLETE')
