"""PC-only premise and command inventory for the same A21 order. No live checks."""
import hashlib
import json
import re
from pathlib import Path

D=Path(__file__).resolve().parent
T=D.parents[1]
R=D/'records'
def check(what,expected,observed):
    ok=expected==observed
    print(what,'expected',expected,'observed',observed,'MATCH' if ok else 'STOP',file=out,flush=True)
    if not ok:
        raise SystemExit(2)

def verified(f,pin,tag):
    b=f.read_bytes()
    check(tag+' '+f.name,pin,hashlib.sha256(b).hexdigest())
    return b

def run():
    reg=json.loads(verified(R/'same29b_inputs.json','a4f4de78d381ea3edc230691c944607e5ff16d99b0a06154b8aba2b4187c675c','工具 §0,1'))
    raw={}
    pins={}
    for i,role,f,h in reg['items']:
        b=verified(T/f,h,role+' '+str(i))
        pins[i]=h
        if i in (1,2,5,6,7,9,13,15):
            raw[i]=b.decode('utf-8-sig').splitlines()
    for a,b in ((1,2),(4,5),(6,7)):
        check('filled receipt '+str(b),'draft sha256 after fill: '+pins[a],raw[b][1])
        check('last line '+str(b),'RESULT: PASS',raw[b][-1])
    rows=[s for s in raw[1] if re.match(r'^C[0-9]+ [|] ',s)]
    check('29B supplement receipt rows',17,len(rows))
    for row in rows:
        k,mode,place,h=row.split(' | ')
        reference=k+' '+mode+' '+str(T/place[3:])+' expected '+h+' | observed '+h+' | MATCH'
        check(k+' text in authenticated receipt only',1,raw[2].count(reference))
    for name in ('research-core','research-analysis'):
        pin=next(r.split()[1] for r in raw[13] if r.startswith(name+' '))
        verified(Path('C:/Users/12254/.codex/skills')/name/'SKILL.md',pin,'前提 §0 '+name)
    check('original synthetic record count only',58,sum(x.endswith(' MATCH') for x in raw[9]))
    check('original synthetic receipt only','RESULT: PASS',raw[9][-1])
    check('original synthetic process only',['exit=0'],[x for x in raw[15] if x.startswith('exit=')])
    check('previous custody account in handoff, line 32',True,'未查到独立可用的隔离摘录' in raw[6][31])
    check('connection condition in order, line 4',True,'本轮在 241 建连超时' in raw[1][3])
    check('no probe in order, line 7',True,'不另发试探' in raw[1][6])
    scan=re.compile(r'(?i)(?:^|[;\n&|{])\s*((?:remove|clear|set|move|rename|stop|copy|start|invoke|out|add)-(?:item|process|content|file|acl|expression|webrequest)|rmdir|rm|mv|del|rd|erase|unlink|sudo|ssh|scp|rsync|icacls|chmod|taskkill|git|curl|pwsh|bash|cmd|kill|tee|truncate|robocopy|python|test-netconnection|ping|tracert)(?=[\s;(]|$)|\.(?:delete|move)\(|(?:^|\s)>>?\s')
    check('initial PC commands',2,len(reg['calls']))
    for r in reg['calls']:
        cmd=reg['common'][:r['prefix']]+r['cmd']
        check(r['note']+' local rc',0,r['rc'])
        check(r['note']+' destructive or connection hits',[],[x.group() for x in scan.finditer(cmd)])
    print('Administrative scope only. No live probe, receipt comparison, server wrapper, fallback or research work in these commands.',file=out)
    print('RESULT: PASS',file=out)

if __name__=='__main__':
    with (R/'same29b_checks.txt').open('x',encoding='utf-8',newline='\n') as out:
        run()
