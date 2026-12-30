"""P12 29H original local Codex calls, referenced software and administrative documents only.
No path discovery, no server logs, no execution of anything inspected.
"""
import hashlib
import json
import re
from pathlib import Path
D=Path(__file__).resolve().parent
T=D.parents[1]
R=D/'records'
FIXED={"log1.json":"7d3885a3ff5ffea583f5b74eea6bfb19d96c601ccee62cc16abe3e34e5f1e3e0","log2.json":"101eeeced1273eb6499e9238110cfc2d3f4d896a4e092185b93dcba613eb6c60","log3.json":"a4ff417975b1ddc80ba42b9bc464e9a1b57ada79b5f7bcf5caae89c3d8ab488b","files.json":"fbe4481803efe18fd1799745e61f34cb7351dc53a4fda055fb4b1ab415342dc2"}
def check(k,want,got):
    equal=want==got
    print(k,'expected',want,'observed',got,'MATCH' if equal else 'HOLD',file=o,flush=True)
    if not equal:
        raise SystemExit(2)

def verified(path,h,label):
    b=path.read_bytes()
    check(label+' '+str(path),h,hashlib.sha256(b).hexdigest())
    return b

def read(name):
    return json.loads(verified(R/name,FIXED[name],'工具 §5').decode('utf-8'))

def run():
    first,second,third=map(read,('log1.json','log2.json','log3.json'))
    for k in ('scope','common','ends'):
        check('same '+k,True,first[k]==second[k]==third[k])
    refs=read('files.json')
    check('roles and references',55,len(refs))
    check('distinct filenames',len(refs),len(set(p for _,p,_ in refs)))
    docs={}
    local={}
    for i,(role,f,h) in enumerate(refs,1):
        b=verified(T/f,h,str(i)+' '+role)
        if i in (1,2,8,9,10,28,29):
            docs[i]=b.decode('utf-8-sig').splitlines()
        if i>29:
            local[str((T/f).relative_to(D).as_posix())]=(b.decode('utf-8'),h)
    for before,after in first['ends']:
        check('receipt '+str(after)+' fill','draft sha256 after fill: '+refs[before-1][2],docs[after][1])
        check('receipt '+str(after)+' last','RESULT: PASS',docs[after][-1])
    for i,n in ((1,17),(28,13)):
        rows=[s for s in docs[i] if re.match(r'^C[0-9]+ [|] ',s)]
        check('links from adjacent receipt only '+str(i),n,len(rows))
        for row in rows:
            key,kind,name,h=row.split(' | ')
            line=key+' '+kind+' '+str(T/name[3:])+' expected '+h+' | observed '+h+' | MATCH'
            check(key+' exact single line in issued receipt',1,docs[i+1].count(line))
    for name in ('research-core','research-analysis'):
        h=next(s.split()[1] for s in docs[10] if s.startswith(name+' '))
        verified(Path('C:/Users/12254/.codex/skills')/name/'SKILL.md',h,'前提 §0 release 07')
    tasks=(('source29h','source29h','source'),('feature_source29h','feature_source','feature_source'),
           ('anchor29h','anchor','anchor'),('verify29h','verify29h','verify'),
           ('trace29h','trace','trace'),('fit_source29h','fit_source','fit_source'),
           ('fold_rules29h','fold_rules','fold_rules'))
    for src,out,wrapper in tasks:
        src+='.py'
        lines,h=local['records/'+out+'.txt']
        stdout=local['records/outer_'+wrapper+'.txt'][0].splitlines()
        check(out+' original exit',['exit=0'],[s for s in stdout if s.startswith('exit=')])
        check(out+' pre/post pin',2,stdout.count('cl1328_wf_origin/p12_29h/'+src+' '+local[src][1]))
        check(out+' result pin',1,stdout.count('cl1328_wf_origin/p12_29h/records/'+out+'.txt '+h))
        check(out+' last line','RESULT: PASS',lines.splitlines()[-1])
        if src=='verify29h.py':
            check(out+' matches',98,sum(s.endswith(' MATCH') for s in lines.splitlines()))
            for k in ('wire29h.py','wf29h.py','PLAN.txt'):
                check('exercise input '+k,2,stdout.count('cl1328_wf_origin/p12_29h/'+k+' '+local[k][1]))
    calls=first['calls']+second['calls']+third['calls']
    check('sequence',list(range(1,55)),[r['n'] for r in calls])
    shell=re.compile(r'(?i)(?:^|[;\n&|{])\s*((?:remove|clear|set|move|rename|stop|copy|start|invoke|out|add)-(?:item|process|content|file|acl|expression|webrequest)|rmdir|rm|mv|del|rd|erase|unlink|sudo|ssh|scp|rsync|icacls|chmod|taskkill|git|curl|pwsh|bash|cmd|kill|tee|truncate|robocopy)(?=[\s;(]|$)|\.(?:delete|move)\(|(?:^|\s)>>?\s')
    risky=re.compile(r'(?:\bos\.(?:system|remove|unlink|rename|replace|kill|chmod)|\bshutil\.(?:rmtree|move|copy)|\bsubprocess\.|\bsocket\.(?:socket|connect)|\brequests\.|\.unlink\(|\.rmdir\()')
    py=[]
    for r in calls:
        label=str(r['n'])+' '+r['note']
        cmd=first['common'][:r['prefix']]+r['cmd']
        check(label+' rc',0,r['rc'])
        check(label+' shell hits',[],[m.group(0) for m in shell.finditer(cmd)])
        check(label+' exclusive new file','body' in r,"'CreateNew'" in cmd)
        if 'body' in r:
            name=r['body']
            check(label+' placeholder',1,cmd.count('@@BODY@@'))
            check(label+' relative target',True,("$f=Join-Path $d '"+name+"'") in cmd)
            if name.endswith(('.py','.sh')):
                check(label+' program hits',[],risky.findall(local[name][0]))
        py.extend(re.findall(r'python -IB -X utf8 "\$d/([^"]+)"',cmd))
    check('programs invoked',[item[0]+'.py' for item in tasks],py)
    print('Coverage: PC calls 1-54 reconstructed from the live Codex command inventory. Bodies at fixed local files. No server commands. Delivery tail in section 5.',file=o)
    print('RESULT: PASS',file=o)

if __name__=='__main__':
    with (R/'audit.txt').open('x',encoding='utf-8',newline='\n') as o:
        run()
