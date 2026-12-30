from pathlib import Path
import re, hashlib, json
D=Path(__file__).resolve().parent
T=D.parents[2]
H={"slot.py":"fe065da8c03de2895d76e21fd2cb63d5530911e22a741bec52d932aceef80597","collect.py":"ed48fd5bd82ccfb5d263ed85376bd0542d685cfb90ab2b4443e2316ef7901097","records/slot.txt":"b2c8d83927cb8bb09d34d7e5046f0fb201eb09d6371e86c7df69d2fa26d05cba","records/outer_slot.txt":"c559ddb8333af786676707f299088eed282da913f81039698519af2c0f8520da","records/terminal.txt":"eb7597af56709fa66ff6754ea9eabbe052da58c115ab52de0dc3154424e02f5f","records/own.txt":"76bd162df36510983276d8f026a7d9e9ec29285dcf55e6aa2950104cfcd3efdd","records/outer_terminal.txt":"c0f978d6664cf1f4f43e754f8740ab1b90ac66b89c16ad12adcb98d2d661c1bf","records/a_log.json":"8cf1b03bc4adf85df0c23e99cdf19518699ae1a6f69ac14ac162f937bc17a646","records/b_log.json":"edacaa980f25a6227e70cd51691f2d149faa6e02cd6dc9105a9dbb590241ae9f"}
def ck(what,x,y):
    print(what,'expected',x,'observed',y,'MATCH' if x==y else 'HOLD',file=o,flush=True)
    if x!=y:raise SystemExit(2)
def run():
    loc={}
    for p,h in H.items():
        raw=(D/p).read_bytes()
        ck('local '+p,True,hashlib.sha256(raw).hexdigest()==h)
        loc[p]=raw.decode()
    a,b=[json.loads(loc['records/'+s+'_log.json']) for s in 'ab']
    ck('prefix',True,a['prefix']==b['prefix'])
    for i,label,p,h in b['files']:
        ck(label+' '+str(i),True,hashlib.sha256((T/p).read_bytes()).hexdigest()==h)
    shell=re.compile(r'(?i)(?:^|[;\n&|{])\s*((?:remove|clear|set|move|rename|stop|copy|start|invoke|out|add)-(?:item|process|content|file|acl|expression|webrequest)|rmdir|rm|mv|del|rd|erase|unlink|sudo|ssh|scp|rsync|icacls|chmod|taskkill|git|curl|pwsh|bash|cmd|kill|tee|truncate|robocopy)(?=[\s;(]|$)|\.(?:delete|move)\(|(?:^|\s)>>?\s')
    risky=re.compile(r'(?:\bos\.(?:system|remove|unlink|rename|replace|kill|chmod)|\bshutil\.(?:rmtree|move|copy)|\bsubprocess\.|\bsocket\.(?:socket|connect)|\brequests\.|\.unlink\(|\.rmdir\()')
    seq=a['calls']+b['calls']
    ck('calls',list(range(92,103)),[r['n'] for r in seq])
    live=[]
    for r in seq:
        n=r['n']
        k=str(n)+' '+r['note']
        suffix=a['firstDir' if n<=95 else 'secondDir']
        cmd=a['prefix'][:r['prefix']-len(suffix)]+suffix+r['cmd']
        ck(k+' exit',0,r['rc'])
        ck(k+' destructive commands',[],[m.group(0) for m in shell.finditer(cmd)])
        ck(k+' exclusive','body' in r or n==102,"'CreateNew'" in cmd)
        if 'body' in r:
            f=r['body']
            ck(k+' body',True,cmd.count('@@BODY@@')==1 and f in loc)
            ck(k+' risky',[],risky.findall(loc[f]))
        if '--script' in cmd:live.append(n)
    ck('only authorized wrapper',[102],live)
    ck('request',1,seq[-1]['cmd'].count('python -B -X utf8 $i49 10.4.42.241 --script $i64 --timeout 90;'))
    outer=loc['records/outer_terminal.txt'].splitlines()
    ck('wrapper rc',1,outer.count('wrapper_rc=0'))
    ck('review rc',1,outer.count('review_exit=0'))
    ck('ssh rc',1,outer.count('[ssh_log] #12770 host=10.4.42.241 rc=0'))
    ck('accepted',True,'status CODE_REFERENCE_MATCH' in loc['records/terminal.txt'].splitlines())
    print('A21 only, direct Codex PowerShell 92..102. 102 uses the original bound wrapper. Current administrative receipt only, original wrapper metadata, request, stdout single line and stderr empty. No other SSH. No shared index or prior log read. Remaining tool tail manually recorded in handoff.',file=o)
    print('RESULT: PASS',file=o)
with (D/'records/audit_slot.txt').open('x',encoding='utf8',newline='\n') as o:run()
