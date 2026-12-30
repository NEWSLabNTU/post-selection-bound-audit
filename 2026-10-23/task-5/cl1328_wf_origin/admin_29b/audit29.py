"""29B original local Codex calls, referenced software and administrative documents only.
No path discovery, no server logs, no execution of anything inspected.
"""
import hashlib
import json
import re
from pathlib import Path
D=Path(__file__).resolve().parent
T=D.parents[1]
R=D/'records'
FIXED={"log1.json":"44a1185eeaae9e3e395e08640e67955815826aeaad49ef9713654a9cffcc1d30","log2.json":"f613373d6f8fb0c3cecb7904838baed5c17df2d1257064557f4edc1af8d46e59","files.json":"31823e043cd239c1325afa672066e01a4be0197bd489755409d817b4df8acf89"}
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
    first,second=read('log1.json'),read('log2.json')
    for k in ('common','scope','ends'):
        check('same '+k,True,first[k]==second[k])
    refs=read('files.json')
    check('premises and supporting files',52,len(refs))
    check('distinct filenames',len(refs),len(set(p for _,p,_ in refs)))
    docs={}
    local={}
    for i,(role,f,h) in enumerate(refs,1):
        b=verified(T/f,h,str(i)+' '+role)
        if i in (1,2,5,6,7,8,9,14,22,23,24):
            docs[i]=b.decode('utf-8-sig').splitlines()
        if i>31:
            local[str((T/f).relative_to(D).as_posix())]=(b.decode('utf-8'),h)
    for before,after in first['ends']:
        check('receipt '+str(after)+' fill','draft sha256 after fill: '+refs[before-1][2],docs[after][1])
        check('receipt '+str(after)+' last','RESULT: PASS',docs[after][-1])
    rows=[s for s in docs[1] if re.match(r'^C[0-9]+ [|] ',s)]
    check('dispatch links from receipt only',8,len(rows))
    for row in rows:
        key,kind,name,h=row.split(' | ')
        line=key+' '+kind+' '+str(T/name[3:])+' expected '+h+' | observed '+h+' | MATCH'
        check(key+' single line in issued receipt',1,docs[2].count(line))
    for name in ('research-core','research-analysis'):
        h=next(s.split()[1] for s in docs[5] if s.startswith(name+' '))
        verified(Path('C:/Users/12254/.codex/skills')/name/'SKILL.md',h,'前提 §0 release 07')
    for src,out,wrapper in [('origin29.py','origin','outer'),('reference29b.py','reference','outer_reference'),('check29.py','check','outer_check')]:
        lines,h=local['records/'+out+'.txt']
        stdout=local['records/'+wrapper+'.txt'][0].splitlines()
        check(out+' original exit',['exit=0'],[s for s in stdout if s.startswith('exit=')])
        check(out+' pre/post pin',2,stdout.count('cl1328_wf_origin/admin_29b/'+src+' '+local[src][1]))
        check(out+' result pin',1,stdout.count('cl1328_wf_origin/admin_29b/records/'+out+'.txt '+h))
        check(out+' last line','RESULT: PASS',lines.splitlines()[-1])
        if src=='check29.py':
            check(out+' matches',58,sum(s.endswith(' MATCH') for s in lines.splitlines()))
    calls=first['calls']+second['calls']
    check('sequence',list(range(1,44)),[r['n'] for r in calls])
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
    check('programs invoked',['origin29.py','reference29b.py','check29.py'],py)
    print('Coverage: PC calls 1-43 reconstructed from the live Codex command inventory. Bodies at fixed local files. No server commands. Delivery tail in section 5.',file=o)
    print('RESULT: PASS',file=o)

if __name__=='__main__':
    with (R/'audit.txt').open('x',encoding='utf-8',newline='\n') as o:
        run()
