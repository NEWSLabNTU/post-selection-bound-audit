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
b=(D/'records/calls_7.json').read_bytes()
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
print("NATIVE",L['session'],"read call inputs only, one thread, no tool outputs")
record(L['session'],8,'R')
record(L['session'],50000,'R')
for skill in ('research-core','research-analysis'):
    record(str(Path(L['session']).parents[4]/'skills'/skill/'SKILL.md'),1,'R')
record(L["here"],2,'D')
record(local("records"),2,'D')
# The ex ante C lists in the saved scripts record bound reads, separate from shell text.
nmarked=0
with Path(L['session']).open("rb") as f:
    for line,rec in enumerate(f,1):
        if line<46614 or b'response_item' not in rec:continue
        try:item=json.loads(rec)
        except ValueError:continue
        p=item.get('payload',{})
        if not isinstance(p,dict) or p.get('type') not in ('function_call','custom_tool_call'):continue
        code=p.get('input') or p.get('arguments','')
        if not isinstance(code,str):continue
        if 'store(' in code and 'records/calls_7.json' in code and 'l.events.length' in code:
            print('TAIL from line',line)
            break
        nmarked+=1
        print('NATIVE LINE',line,p.get('name'),p.get('call_id'),sha(code.encode()),'first',code[:90].replace('\n',' '))
        if line<=46821:
            for op,ids in L['pre'].get(str(line),{}).items():mark(ids,line,op)
            tags=re.findall(r"""eval\(load\(['"]([^'"]+)['"]\)\)""",code)
            print('PRE CALL',line,tags)
            if 'qRead6' in tags:
                print('PRE READ',line,code.replace('\n',' ')[:1250])
                for k in set(re.findall(r'(?<!\w)([0-9]{2,4})(?!\w)',code.split('qRead6',1)[1].split(']',1)[0])):
                    if k in r:record(r[k],line,'R')
            if 'go' in tags:
                print('PRE RUN',line,code[:450].replace('\n',' '))
        # Review direct commands only, apart from non-executed software text in the editor.
        for pat in (r'(?i)(?:^|[\n;])\s*(?:ssh|scp|sudo|rsync|rm|mv|remove-item|move-item|kill|stop-process|start-process|invoke-command|bash|git\s+push)\s+',r'tools\.(?:exec_command|write_stdin)\('):
            for m in re.finditer(pat,code):
                print('NATIVE REVIEW',line,code[m.start():m.end()+86].replace('\n',' '))
print("NATIVE INPUTS",nmarked)
for i,e in enumerate(L['events'],1):
    if 'add' in e:
        for k in e['add']:
            record(local(k),i,'A')
        print('ADD',i,e['add'])
        continue
    cmd=e['cmd']
    print('recorded exit',i,'observed=',e.get('exit'),'expected=',0)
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
        if l.startswith(('claims: ','flags: ','RESULT: ','POS ','NEG ','Traceback','TypeError:','saved contact','original methods','unchanged except','same original fixtures','RETURNED META','LOCAL TIME','SAVED ','readback','static release only','unchanged receiver','request full SHA','actual and predicted','empty stderr','CONSUMER','program stable','same gate','same original','script observed=','PASS synthetic','CANDIDATE ','candidate stable ','plan stable ','output PUBLICATION_6.json','TerminatorExpectedAtEndOfString')):
            print('OBSERVED',k,j,l[:305])
    for p in ('POS ','NEG ','no writer ','no original record ','RESULT: PASS','cl131'):
        print('COUNT',k,p,sum(l.startswith(p) for l in lines))
lines=logtext(876)
for word in ('wire ','static ','NEG ','POS ','EDITOR ','written ','PASS PC ','REVIEW REQUEST '):
    which=[i for i,line in enumerate(lines,1) if line.startswith(word)]
    print('TAGS',word,len(which),'LINES',which)
print('CHECKS WITH OBSERVED / EXPECTED (including hashes and writing)',sum(' observed= ' in line and ' expected= ' in line for line in lines))
print('No remote logs or truth inputs for this work. Only the approved software pins and synthetic in-memory data.')
print('Self-read and report tail are described in the handoff. Standard library, NumPy, direct tooling caches and review-internal dependency reads are not traced.')
print('TAIL READS',inspected,L['outcomes'])
mark([*inspected,*L['outcomes'],],50000,'R')
roles={}
for label,items in L['roles'].items():
    for key in items:roles.setdefault(r[str(key)].replace('/','\\'),[]).append(label)
tools={r[str(i)].replace('/','\\') for i in L['tools']}
with (D/'records/premises_7.tsv').open('x',encoding='utf-8',newline='') as f:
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
ck('record unchanged',sha((D/'records/calls_7.json').read_bytes()),sys.argv[2])
self_pin()
print('SCAN COMPLETE')
