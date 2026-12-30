"""D-limited audit of this live Codex command inventory. No log traversal or dispatch."""
import hashlib
import json
import re
from pathlib import Path
D=Path(__file__).resolve().parent
T=D.parents[3]
R=D/'records'
FIXED={"log1.json":"545398057de3c898d69dc446677412b86f1d164c8e60b5a7af8080cd4ca2c083","log2.json":"74e65be8cdd358160ed910a3e70d00816c5ccf4e18b7dab1623ef47b8a9b5f27","log3.json":"7d0b6d74e9ff87ea1c627a3473fd2195ba9a30486f151261ad311a524019c4f1","log4.json":"0346513038cee66b568ff85faa26883025c6244411d95969846fc2344fa5097d","log5.json":"09dd7fb6a30de3fd95ba8a9ab89535ef37aa3b2ab75f57fe68b3b1ccafa97e16","files.json":"284bf12db312383963b474330a33090fec69745d487b25509adca5c4ea03bfeb"}
def ck(label,want,got):
    equal=want==got
    print(label,'expected',want,'observed',got,'MATCH' if equal else 'HOLD',file=o,flush=True)
    if not equal:raise SystemExit(2)
def digest(b):return hashlib.sha256(b).hexdigest()
def get(path,h,role):
    b=path.read_bytes()
    ck(role+' '+str(path),h,digest(b))
    return b
def read(name):
    return json.loads(get(R/name,FIXED[name],'工具 §5'))
def run():
    logs=[read('log%d.json'%j) for j in range(1,6)]
    top=logs[0]
    for k in ('scope','common','dir','ends'):
        ck(k,True,all(v[k]==top[k] for v in logs))
    refs=read('files.json')
    ck('files',106,len(refs))
    ck('distinct',len(refs),len({f for _,f,_ in refs}))
    docs={}
    local={}
    for i,(label,path,h) in enumerate(refs,1):
        raw=get(T/path,h,str(i)+' '+label)
        if i in (1,2,6,7,8,9,10,11,12,13,14,38,39,47,48,49,52,53,54,55):
            docs[i]=raw.decode('utf-8-sig').splitlines()
        if i>55:
            local[(T/path).relative_to(D).as_posix()]=(raw.decode('utf8'),h)
    for i,j,n in top['ends']:
        ck('fill '+str(i),'draft sha256 after fill: '+refs[i-1][2],docs[j][1])
        ck('end '+str(i),'RESULT: PASS',docs[j][-1])
        ck('count '+str(i),'claims: %d (deferred to executor: 0)'%n,docs[j][2])
        # Do not descend into referenced third-party archives, logs or data.
        claims=[line.split(' | ') for line in docs[i] if re.match(r'^C\d+ [|] ',line)]
        ck('declared '+str(i),n,len(claims))
        for k,kind,file,h in claims:
            ack=k+' '+kind+' '+str(T/file[3:])+' expected '+h+' | observed '+h+' | MATCH'
            ck('receipt '+str(i)+' '+k,1,docs[j].count(ack))
    for name in ('research-core','research-analysis'):
        h=next(t.split()[1] for t in docs[12] if t.startswith(name+' '))
        get(Path('C:/Users/12254/.codex/skills')/name/'SKILL.md',h,'前提 §0 release 07')
    tasks=(('source_i','source'),('recipe','recipe'),('bind_i','bind'),('test_request','request'),
           ('diagnose','diagnosis'),('test_request_r2','request_r2'),('make_routes','origins'),
           ('admit_241','admit'),('pair241','pair241'),('test_port','port'),
           ('test_custody','custody'),('test_entry','entry'))
    rel=D.relative_to(T).as_posix()+'/'
    for src,out in tasks:
        src+='.py'
        rows,h=local['records/'+out+'.txt']
        stdout=local['records/outer_'+out+'.txt'][0].splitlines()
        ck(out+' original exit',['exit=2' if out=='request' else 'exit=0'],
           [s for s in stdout if s.startswith('exit=')])
        ck(out+' pre/post',2,stdout.count(rel+src+' '+local[src][1]))
        ck(out+' record',1,stdout.count(rel+'records/'+out+'.txt '+h))
        if out=='diagnosis':
            ck('diagnostic raw value',True,'sys.dont_write_bytecode True' in rows.splitlines())
        else:
            ck(out+' last','ok rc expected 0 observed 44 HOLD' if out=='request' else 'RESULT: PASS',
               rows.splitlines()[-1])
        print(out,'comparison lines',sum(x.endswith(' MATCH') for x in rows.splitlines()),file=o)
        if out in ('request','request_r2','port','custody','entry'):
            plan='PLAN_'+out.split('_')[0].upper()+'.txt'
            ck('plan '+out,2,stdout.count(rel+plan+' '+local[plan][1]))
    calls=[item for part in logs for item in part['calls']]
    ck('sequence',list(range(1,83)),[r['n'] for r in calls])
    shell=re.compile(r'(?i)(?:^|[;\n&|{])\s*((?:remove|clear|set|move|rename|stop|copy|start|invoke|out|add)-(?:item|process|content|file|acl|expression|webrequest)|rmdir|rm|mv|del|rd|erase|unlink|sudo|ssh|scp|rsync|icacls|chmod|taskkill|git|curl|pwsh|bash|cmd|kill|tee|truncate|robocopy)(?=[\s;(]|$)|\.(?:delete|move)\(|(?:^|\s)>>?\s')
    risky=re.compile(r'(?:\bos\.(?:system|remove|unlink|rename|replace|kill|chmod)|\bshutil\.(?:rmtree|move|copy)|\bsubprocess\.|\bsocket\.(?:socket|connect)|\brequests\.|\.unlink\(|\.rmdir\()')
    py=[]
    live=[]
    for r in calls:
        n=r['n']
        label=str(n)+' '+r['note']
        suffix=top['dir'] if n>=3 else ''
        prefix=top['common'][:r['prefix']-len(suffix)]+suffix
        ck(label+' prefix',True,len(prefix)==r['prefix'] and prefix.endswith(';'))
        cmd=prefix+r['cmd']
        ck(label+' exit',2 if n==27 else 0,r['rc'])
        ck(label+' destructive or extra network calls',[],[m.group(0) for m in shell.finditer(cmd)])
        ck(label+' exclusive','body' in r or n==59,"'CreateNew'" in cmd)
        if 'body' in r:
            name=r['body']
            ck(label+' placeholder',1,cmd.count('@@BODY@@'))
            ck(label+' named target',True,("$f=Join-Path $d '"+name+"'") in cmd)
            body=local[name][0].removesuffix('\n')
            full=cmd.replace('@@BODY@@',body.replace('\n','\r\n') if r['cr'] else body)
            print('command bytes sha256',n,digest(full.encode()),file=o)
        else:
            print('command bytes sha256',n,digest(cmd.encode()),file=o)
        py.extend(re.findall(r'python -IB -X utf8 "\$d/([^"]+)"',cmd))
        if re.search(r'python -B -X utf8 \$i49',cmd):
            ck('only scoped SSH',1,cmd.count('python -B -X utf8 $i49 10.4.42.241 --script "$d/preflight_241.sh" --timeout 90;'))
            live.append(n)
    ck('local script calls',[v[0]+'.py' for v in tasks],py)
    ck('single bound wrapper',[59],live)
    for name,(body,h) in local.items():
        if name.endswith(('.py','.sh','.template')):
            ck('destructive calls '+name,[],risky.findall(body))
    ck('request is the same script',local['preflight_241.sh'][0].splitlines(),docs[53])
    ck('remote writes or deletion',[],re.findall(r'\b(?:sudo|rm|mv|kill|reboot|chmod|truncate|rmdir|touch|O_CREAT|O_RDWR|O_WRONLY)\b',local['preflight_241.sh'][0]))
    ck('single authorized SSH subprocess',1,sum('p = subprocess.run(cmd,' in line for line in docs[49]))
    ck('own metadata and streams',[10,1,0],list(map(len,(docs[52],docs[54],docs[55]))))
    print('Coverage: PowerShell 1-82, live Codex command inventory. Command 59 original C3895. SSH #12767 request lines 1..'+str(len(docs[53]))+', stdout 1, stderr empty, metadata 1..10. Original wrapper also appends index.jsonl; no reading that shared index. No unrelated log opened. See section 5 for tail and limits.',file=o)
    print('RESULT: PASS',file=o)
with (R/'audit.txt').open('x',encoding='utf8',newline='\n') as o:run()
