"""Inventory and compare the second segment, from Codex's current PS command history.
No scan of any directory, SSH transport, private file, old log or previous experiment.
"""
import ast,hashlib,json,re
from pathlib import Path
D=Path(__file__).resolve().parent
T=D.parents[4]
R=D/'records'
FIXED={"calls1.json":"39cab247c624c4785f33a04c7c087d9b86bbec37364993396661480201a1edde","calls2.json":"36e0141d5f3b11e2bb9a2c3a69a6335b10296c7f5d39cf81a370fd5d950788e5","calls3.json":"80593d7520c35fafa49f14d622f25741e8f1afbae0a5f9bb26375940ccd21506","calls4.json":"2f01fb48a6758008a35f4eac5f51f9c8d8e0d6a59de3ea325acb0737c83a502d","refs1.json":"4a88b6503cbaef0cca462c50fc5d9d4d1c61805297f9442e8158a6938f3f84da","refs2.json":"507745cac1272b339e94c135a8e405e683e537435c6201ee54efce55ec67324c"}
def ck(label,want,got):
    equal=want==got
    print(label,'expected',want,'observed',got,'MATCH' if equal else 'HOLD',file=o,flush=True)
    if not equal:raise SystemExit(2)
def digest(b):return hashlib.sha256(b).hexdigest()
def get(path,h,role):
    b=path.read_bytes()
    ck(role+' '+str(path.relative_to(T) if T in path.parents else path.name),h,digest(b))
    return b
def read(name):
    return json.loads(get(R/name,FIXED[name],'工具 §5'))
def run():
    logs=[read('calls%d.json'%j) for j in range(1,5)]
    top=logs[0]
    print(top['scope'],file=o)
    refs=read('refs1.json')+read('refs2.json')
    ck('files',128,len(refs))
    ck('distinct',len(refs),len({f for _,_,f,_ in refs}))
    docs={}
    local={}
    files={}
    hashes={}
    for i,label,path,h in refs:
        files[i]=path
        hashes[i]=h
        raw=get(T/path,h,'C%d '%i+label)
        if i in (12,56,57,95,96,106,107,123,124,127,128,155):
            docs[i]=raw.decode('utf-8-sig').splitlines()
        if D in (T/path).parents:
            local[(T/path).relative_to(D).as_posix()]=(raw.decode('utf8'),h)
    for i,j,n in top['ends']:
        ck('fill '+str(i),'draft sha256 after fill: '+hashes[i],docs[j][1])
        ck('end '+str(i),'RESULT: PASS',docs[j][-1])
        ck('count '+str(i),'claims: %d (deferred to executor: 0)'%n,docs[j][2])
        claims=[line.split(' | ') for line in docs[i] if re.match(r'^C\d+ [|] ',line)]
        ck('declared '+str(i),n,len(claims))
        for k,kind,file,h in claims:
            ack=k+' '+kind+' '+str(T/file[3:])+' expected '+h+' | observed '+h+' | MATCH'
            ck('receipt '+str(i)+' '+k,1,docs[j].count(ack))
    for name in ('research-core','research-analysis'):
        h=next(t.split()[1] for t in docs[12] if t.startswith(name+' '))
        get(Path('C:/Users/12254/.codex/skills')/name/'SKILL.md',h,'前提 §0 release 07 '+name)
    rows=[row.split('\t') for row in docs[155][1:]]
    ck('runtime declarations',31,len(rows))
    ck('unique scripts',31,len({r[2] for r in rows}))
    for role,i,p,h in rows:
        ck('program '+i,(files[int(i)],hashes[int(i)]),(p,h))
    ck('no other controller or test candidate',[],[p for _,i,p,_ in rows if int(i) in (105,120,121,125,147,149,151)])
    tasks=(('writers','writers','PLAN_WRITERS'),('config_chain','config_chain','PLAN_CONFIG'),
           ('accept_first','first','PLAN_FIRST'),('size_i','space',None),('accept_c4513','c4513','PLAN_C4513'))
    rel=D.relative_to(T).as_posix()+'/'
    for src,out,plan in tasks:
        src+='.py'
        record,h=local['records/'+out+'.txt']
        stdout=local['records/outer_'+out+'.txt'][0].splitlines()
        ck(out+' exit',['exit=0'],[s for s in stdout if s.startswith('exit=')])
        ck(out+' pre/post',2,stdout.count(rel+src+' '+local[src][1]))
        ck(out+' receipt',1,stdout.count(rel+'records/'+out+'.txt '+h))
        ck(out+' final','RESULT: PASS',record.splitlines()[-1])
        if plan:
            plan+='.txt'
            ck(out+' plan before/after',2,stdout.count(rel+plan+' '+local[plan][1]))
            ck(out+' plan names script',True,local[src][1] in local[plan][0])
        print(out,'lines',len(record.splitlines()),'comparison rows',sum(t.endswith(' MATCH') for t in record.splitlines()),file=o)
    calls=[c for group in logs for c in group['calls']]
    ck('sequence',list(range(114,183)),[c['n'] for c in calls])
    shell=re.compile(r'(?i)(?:^|[;\n&|{])\s*((?:remove|clear|set|move|rename|stop|copy|start|invoke|out|add)-(?:item|process|content|file|acl|expression|webrequest)|rmdir|rm|mv|del|rd|erase|unlink|sudo|ssh|scp|rsync|icacls|chmod|taskkill|git|curl|pwsh|bash|cmd|kill|tee|truncate|robocopy)(?=[\s;(]|$)|\.(?:delete|move)\(|(?:^|\s)>>?\s')
    py=[]
    live=[]
    for c in calls:
        n=c['n']
        label=str(n)+' '+c['note']
        suffix=top['dirs'][int(n>=131)]
        pre=top['common'][:c['prefix']-len(suffix)]
        ck(label+' preamble',True,pre.endswith(';') and len(pre+suffix)==c['prefix'])
        cmd=c['cmd']
        ck(label+' exit',0,c['rc'])
        ck(label+' destructive or network',[],[m.group(0) for m in shell.finditer(pre+suffix+cmd)])
        ck(label+' exclusive','body' in c,"'CreateNew'" in cmd)
        ck(label+' old log usage',[],re.findall(r'\$i5[2345]\b',cmd))
        if 'body' in c:
            name=c['body']
            ck(label+' placeholder',1,cmd.count('@@BODY@@'))
            ck(label+' named target',True,("$f=Join-Path $d '"+name+"'") in cmd)
            body=('\n'.join(docs[95]) if n==117 else local[name][0].removesuffix('\n'))
            cmd=cmd.replace('@@BODY@@',body.replace('\n','\r\n') if c['cr'] else body)
        print('command with masked unused constants',n,digest((pre+suffix+cmd).encode()),file=o)
        py.extend(re.findall(r'python -IB -X utf8 "\$d/([^"]+)"',c['cmd']))
        if re.search(r'python .*?(?:\$i49|ssh_log\.py)',c['cmd']):live.append(n)
    ck('local script calls',[v[0]+'.py' for v in tasks],py)
    ck('no live call',[],live)
    deny={'remove','unlink','rename','rmdir','rmtree','kill','chmod','system','fork','posix_spawn','Popen','connect','sendto','bind','execv','truncate'}
    for name,(body,h) in local.items():
        if not name.endswith('.py'):continue
        calls=[a.func for a in ast.walk(ast.parse(body)) if isinstance(a,ast.Call)]
        ck('destructive and network Python calls '+name,[],
           [ast.unparse(a) for a in calls if isinstance(a,ast.Attribute) and a.attr in deny
            and isinstance(a.value,ast.Name) and a.value.id in ('os','socket','shutil','subprocess','sys')])
    common=get(T/files[126],hashes[126],'工具 §4 C4513').decode('utf8')
    ck('only common supervisor subprocess',[143],
       [n.lineno for n in ast.walk(ast.parse(common)) if isinstance(n,ast.Call)
        and isinstance(n.func,ast.Attribute) and isinstance(n.func.value,ast.Name) and n.func.value.id=='subprocess'])
    print('Coverage: Codex PS 114–182, mutation/transport patterns in actual commands, AST for direct risky module calls in new code. No recursive reads. C4513 three local artificial worker invocations from the comparator only. Excludes gate internals, native libs, previous-scope SSH and unused callback implementations. See handoff for tail.',file=o)
    print('RESULT: PASS',file=o)
with (R/'audit_next.txt').open('x',encoding='utf8',newline='\n') as o:run()
