"""P12 29H original local Codex calls, referenced software and administrative documents only.
No path discovery, no server logs, no execution of anything inspected.
"""
import hashlib
import json
import re
from pathlib import Path
D=Path(__file__).resolve().parent
T=D.parents[2]
R=D/'records'
FIXED={"log1.json":"9215b2c35f0334a6b0a38c2336807cb27d422846288824ef2950054ff15231a4","log2.json":"ce914085bd262da4745a0882fac84053ff8817a8255c8d356ac78375b18289be","log3.json":"039f0134137bded614f1a7897afb7c34a12a7d9228662d803bb82145cdd9e390","files.json":"4990718d45e9e75546160b20e3a1fe99bba9783b48e0a103c0f2398e5b46ff2c"}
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
    for k in ('scope','common','firstprefix','ends'):
        check('same '+k,True,first[k]==second[k]==third[k])
    refs=read('files.json')
    check('roles and references',43,len(refs))
    check('distinct filenames',len(refs),len(set(p for _,p,_ in refs)))
    docs={}
    local={}
    for i,(role,f,h) in enumerate(refs,1):
        b=verified(T/f,h,str(i)+' '+role)
        if i in (1,2,4,5,6,7,11,12,14):
            docs[i]=b.decode('utf-8-sig').splitlines()
        if i>29:
            local[str((T/f).relative_to(D).as_posix())]=(b.decode('utf-8'),h)
    for before,after in first['ends']:
        check('receipt '+str(after)+' fill','draft sha256 after fill: '+refs[before-1][2],docs[after][1])
        check('receipt '+str(after)+' last','RESULT: PASS',docs[after][-1])
    for i,n in ((1,18),(4,17),(6,13),(11,62)):
        rows=[s for s in docs[i] if re.match(r'^C[0-9]+ [|] ',s)]
        check('links from adjacent receipt only '+str(i),n,len(rows))
        for row in rows:
            key,kind,name,h=row.split(' | ')
            line=key+' '+kind+' '+str(T/name[3:])+' expected '+h+' | observed '+h+' | MATCH'
            check(key+' exact single line in issued receipt',1,docs[i+1].count(line))
    for name in ('research-core','research-analysis'):
        h=next(s.split()[1] for s in docs[14] if s.startswith(name+' '))
        verified(Path('C:/Users/12254/.codex/skills')/name/'SKILL.md',h,'前提 §0 release 07')
    tasks=(('terms','terms','terms'),('deps','deps','deps'),('verify_h','verify','verify'))
    for src,out,wrapper in tasks:
        src+='.py'
        lines,h=local['records/'+out+'.txt']
        stdout=local['records/outer_'+wrapper+'.txt'][0].splitlines()
        check(out+' original exit',['exit=0'],[s for s in stdout if s.startswith('exit=')])
        check(out+' pre/post pin',2,stdout.count('cl1328_wf_origin/p12_29h/fit_h/'+src+' '+local[src][1]))
        check(out+' result pin',1,stdout.count('cl1328_wf_origin/p12_29h/fit_h/records/'+out+'.txt '+h))
        check(out+' last line','RESULT: PASS',lines.splitlines()[-1])
        if src=='verify_h.py':
            check(out+' matches',865,sum(s.endswith(' MATCH') for s in lines.splitlines()))
            for k in ('kernels.py','prepare_h.py','choose_h.py','PLAN.txt'):
                check('exercise input '+k,2,stdout.count('cl1328_wf_origin/p12_29h/fit_h/'+k+' '+local[k][1]))
    calls=first['calls']+second['calls']+third['calls']
    check('sequence',list(range(1,30)),[r['n'] for r in calls])
    shell=re.compile(r'(?i)(?:^|[;\n&|{])\s*((?:remove|clear|set|move|rename|stop|copy|start|invoke|out|add)-(?:item|process|content|file|acl|expression|webrequest)|rmdir|rm|mv|del|rd|erase|unlink|sudo|ssh|scp|rsync|icacls|chmod|taskkill|git|curl|pwsh|bash|cmd|kill|tee|truncate|robocopy)(?=[\s;(]|$)|\.(?:delete|move)\(|(?:^|\s)>>?\s')
    risky=re.compile(r'(?:\bos\.(?:system|remove|unlink|rename|replace|kill|chmod)|\bshutil\.(?:rmtree|move|copy)|\bsubprocess\.|\bsocket\.(?:socket|connect)|\brequests\.|\.unlink\(|\.rmdir\()')
    py=[]
    for r in calls:
        label=str(r['n'])+' '+r['note']
        prefix=first['firstprefix' if r['n']==1 else 'common'][:r['prefix']]
        check(label+' prefix complete',True,prefix.endswith(';'))
        cmd=prefix+r['cmd']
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
    print('Coverage: PC calls 1-29 reconstructed from the live Codex command inventory. Bodies at fixed local files. No server commands. Delivery tail in section 5.',file=o)
    print('RESULT: PASS',file=o)

if __name__=='__main__':
    with (R/'audit.txt').open('x',encoding='utf-8',newline='\n') as o:
        run()
