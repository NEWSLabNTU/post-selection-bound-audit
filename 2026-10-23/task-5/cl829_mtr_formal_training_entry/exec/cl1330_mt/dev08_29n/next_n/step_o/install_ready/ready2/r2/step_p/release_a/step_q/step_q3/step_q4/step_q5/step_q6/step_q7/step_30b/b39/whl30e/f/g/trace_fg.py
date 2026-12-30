from pathlib import Path
import ast,hashlib,re,sys,csv,json
D=Path(__file__).resolve().parent
def h(x):return hashlib.sha256(x).hexdigest()
def ck(k,a,b):
    print(k,'observed=',a,'expected=',b,flush=True)
    if a!=b:raise SystemExit(1)
def locked():
    ck('self',h(Path(__file__).read_bytes()),sys.argv[1])
    raw=(D/'records/events_fg.json').read_bytes()
    ck('event log',h(raw),sys.argv[2])
    return json.loads(raw.decode('utf-8'))
L=locked()
print('SOURCE',L['source'])
print('R read X executed A added W written P direct path presence check')
print('T5-relative except this session. Includes explicit tool inputs and script fixed envelopes, not OS tracing.')
paths={}
def rec(name,pos,m):
    key=name.replace('/','\\')
    paths.setdefault(key,set()).add((pos,m))
def key(i):return L['refs'][str(i)].replace('/','\\')
def mark(ids,pos,m):
    for i in ids:rec(key(i),pos,m)
def data(i):return Path(key(i)).read_bytes()
def lines(i):
    b=data(i)
    return b.decode('utf-16' if b[:2] in (b'\xff\xfe',b'\xfe\xff') else 'utf-8-sig').splitlines()
verbs=re.compile(r'(?i)(?:^|[\n;|])\s*(?:sudo|ssh|scp|rsync|rm|del|mv|move|cp|rmdir|taskkill|kill|bash|(?:start|stop)-process|(?:add|set|clear)-content|(?:move|remove|copy|new)-item|out-file|tee-object|invoke-command|git\s+push)(?=\s|$)')
server=[]
hits=0
native=0
if Path(L['session']).is_file():
    active=False
    with Path(L['session']).open(encoding='utf-8') as f:
        for i,line in enumerate(f,1):
            if 'function_call' not in line:continue
            item=json.loads(line)
            p=item.get('payload') or {}
            if type(p) is not dict or p.get('type') not in ('function_call','custom_tool_call'):continue
            s=p.get('input') or p.get('arguments') or ''
            if not isinstance(s,str):continue
            if 'NATIVE-END-ROLE-30G' in s:active=True
            if not active:continue
            if 'STOP-NATIVE-WORKER-FG' in s:break
            print('CALL',i,p.get('name'),p.get('call_id'),h(s.encode()))
            native+=1
            for m in verbs.finditer(s):print('SOURCE VERB',i,repr(m.group()))
print('NATIVE COUNT',native,'Authority for expanded calls = events_fg.json, not output text or generated code')
for pos,event in enumerate(L['events'],45):
    if 'add' in event:
        print(pos,'ADD',event['add'])
        for n in event['add']:rec(L['here']+'\\'+n,pos,'A')
        continue
    cmd=event['cmd']
    print(pos,cmd.split()[0],event['tag'],'observed=',event.get('exit'),'expected=',0)
    for m in verbs.finditer(cmd):
        hits+=1
        print('SHELL MATCH',pos,repr(m.group()),cmd[m.start():m.end()+245])
    if re.search(r'(?i)(?:^|\n|;|\|)\s*(?:sudo|ssh|scp|rsync|bash)\b|ssh_log\.py\s+\d',cmd):server.append(pos)
    for m in re.finditer(r"'(cl[\w._/\\-]+\.[\w]+)'",cmd):
        start=cmd[:m.start()]
        rec(m[1],pos,'X' if start.endswith('python -B -X utf8 ') else
            'W' if start.endswith('Tee-Object -FilePath ') else 'R')
    for k,mode in [('fixed','R'),('writes','W'),('executed','X')]:mark(L[k].get(str(pos),[]),pos,mode)
for pos in [47,104,128]:rec(L['session'],pos,'R')
rec(str(Path(key(3206)).with_name('start_probe.py')),96,'P')
print('MATCH COUNT',hits)
ck('remote command heads',server,[])
for i in L['src']:
    tree=ast.parse(data(i))
    for v in ast.walk(tree):
        if isinstance(v,ast.Call):
            a=ast.unparse(v.func)
            if a in ('exec','compile','eval','subprocess.run','open') or a.endswith(('.open','.write_bytes','.write_text','.remove','.unlink','.system','.mkdir','.replace','.rename','.rmdir','.rglob','.glob','.write','.writestr')):
                print('PY REVIEW',i,v.lineno,ast.unparse(v)[:160])
for i in L['read']:
    ls=lines(i)
    print('EVIDENCE',i,'lines',len(ls),'comparison lines',sum('observed=' in line and 'expected=' in line for line in ls))
    for n,t in enumerate(ls,1):
        if t.startswith(('saved ','READY ','TWO SOFTWARE','runtime modules','template and expected','ORIGINAL ','PC SOURCE ONLY','probe input','PROBE LOCATION','NAME COUNTS','RESULT: PASS','remaining original documents','01_s06_f3 remaining','03_s07_f3 remaining')):
            print(i,n,t[:300])
mark(L['src']+L['read'],128,'R')
print('Operations 126 onward cover this scan itself, the new log, premises, final documents and gates. Described separately in delivery.')
print('Native ID scan examines function-call inputs only. Does not cover direct host edits outside Codex or internal reads by original gate or platform libraries.')
roles={}
for label,ids in L['roles'].items():
    for i in ids:roles.setdefault(key(i),[]).append(label)
tools=set(key(i) for i in L['tool'])
print('OMITTED premises',sorted(set(roles)-set(paths)))
with (D/'records/premises_fg.tsv').open('x',encoding='utf-8',newline='') as out:
    w=csv.writer(out,delimiter='\t',lineterminator='\n')
    w.writerow(['分类','交接依据','路径','序号及操作'])
    for name,ops in sorted(paths.items()):
        a,b='背景','定位及旧版说明'
        if name in roles:a,b='前提','若改变，交接第'+'、'.join(roles[name])+'节需重核'
        elif name in tools or name==L['session']:a,b='工具','审计或文证工具'
        if any(c=='P' for j,c in ops):a,b='背景','单独路径探查，原版来源是 outer.in 内层'
        w.writerow([a,b,name,' '.join(str(i)+c for i,c in sorted(ops))])
print('PREMISES',len(paths))
locked()
print('DONE')
