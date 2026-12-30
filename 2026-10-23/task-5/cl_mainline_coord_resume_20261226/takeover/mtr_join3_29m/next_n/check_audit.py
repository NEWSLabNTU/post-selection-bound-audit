from pathlib import Path
import re,json,hashlib
D=Path(__file__).resolve().parent
T=D.parents[3]
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def eq(name,v,target):
    print(name,'observed',v,'expected',target,flush=True)
    if v!=target:raise ValueError(name)
pins={}
for line in (D/'premises.tsv').read_text('utf8').splitlines():
    idx,name,want=line.split('\t')
    pins[int(idx)]=p=T/name
    eq(name,sha(p),want)
for i in (1,3,5,7):
    raw=pins[i+1].read_text('utf-8-sig').splitlines()
    eq(str(i)+' hash','draft sha256 after fill: '+sha(pins[i]) in raw,True)
    eq(str(i)+' result',raw[-1],'RESULT: PASS')
for i in (27,32,39):
    eq(str(i)+' end',pins[i].read_text('utf-8-sig').splitlines()[-1],'RESULT: PASS')
    eq(str(i)+' rc',any(e.startswith('EXIT 0 ') for e in pins[i-1].read_text('utf-8-sig').splitlines()),True)
print('Own Codex commandExecution through input manifest. Prior thread and tool outputs excluded.')
pat=re.compile(r'(?i)(?<![\w-])(?:remove-item|rm|rd|rmdir|del|erase|move-item|mv|unlink|rmtree|kill|taskkill|stop-process|shutdown|ssh|scp|curl|wget|git\s+(?:reset|clean|push))(?![\w-])')
cmd=[json.loads(t) for t in (D/'records/commands.jsonl').read_text('utf8').splitlines()]
eq('commands',len(cmd),44)
matches=[]
for i,x in enumerate(cmd,1):
    tag=('前提 0' if i<=4 else '前提 1' if i in (*range(5,28),42) else '前提 2' if i in range(28,34)
        else '前提 3' if i in (34,36,37,38,39) else '工具')
    terms=pat.findall(x['command'])
    print(i,tag,x['id'],terms)
    if terms:matches.append(i)
    eq('command return',x['exitCode'],0)
print('lexical matches',matches)
print('First 44 commands only. Non-shell changes and later administrative collection covered separately.')
print('RESULT: PASS')
