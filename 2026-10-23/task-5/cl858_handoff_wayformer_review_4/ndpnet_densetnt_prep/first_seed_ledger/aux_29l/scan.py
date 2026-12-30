from pathlib import Path
import sys,json,re,hashlib
D=Path(__file__).resolve().parent
R=D/'records'
hits=re.compile(r'(?i)(?<![\w.-])(?:rm|rmdir|remove-item|clear-content|del|erase|move|move-item|mv|kill|taskkill|stop-process|ssh|scp|rsync|sudo|chown|chmod|unlink|rmtree|truncate|set-content|writealltext|add-content|out-file|new-item|start-process|copy-item|push|tee-object)(?![\w.-])|writealltext|>>?')
def check(tag,x,y):
    print(tag,'observed=',x,'expected=',y)
    if x!=y: raise ValueError(tag)
def digest(p):
    return hashlib.sha256(p.read_bytes()).hexdigest()
def inspect(tag,cmd):
    print(tag,'matches',hits.findall(cmd),'paths/tokens',re.findall(r'(?i)[\w.$/\\-]+\.(?:ps1|py|jsonl|md|txt|json|tsv)\b|\$pins\[[^\]]+\]|Show-29LSource \d+',cmd))
check('scan.py',digest(D/'scan.py'),sys.argv[1])
seq=0
for name,h in [('commands1.jsonl','fc482706cac8443661de74deca58ef1cb2a3a4ad38ff695659d70256dae90826'),('commands15.jsonl','f692fc4d2c5707d5bef80d899ea7378192069d5e21b843eaa720f503c2b916f5')]:
    check(name,digest(R/name),h)
    for row in (R/name).read_text(encoding='utf8').splitlines():
        item=json.loads(row)
        seq+=1
        check('command',(item['ordinal'],item['exit']),(seq,0))
        inspect(seq,item['cmd'])
check('coverage',seq,22)
for name in ['step0.ps1','run.ps1','ndp29l.py','verify.py']:
    inspect(name,(D/name).read_text(encoding='utf8'))
for name in ['first.txt','run.txt','step0.txt']:
    print(name,digest(R/name))
print('Not covered: dynamic aliases, internal imports, packaging after command 22. See register.')
check('scan.py after',digest(D/'scan.py'),sys.argv[1])
