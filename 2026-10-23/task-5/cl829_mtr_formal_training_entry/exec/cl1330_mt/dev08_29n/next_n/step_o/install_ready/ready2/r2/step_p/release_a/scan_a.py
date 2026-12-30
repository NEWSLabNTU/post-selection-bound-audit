from pathlib import Path
from hashlib import sha256
import sys, json
here=Path(__file__).resolve().parent
def eq(name,got,want):
    print(name,'observed=',got,'expected=',want,flush=True)
    if got!=want: raise SystemExit(1)
def sha(raw):return sha256(raw).hexdigest()
def read(i):
    name,pin=pins[str(i)]
    p=Path(name)
    eq('C%s file'%i,p.is_file(),True)
    b=p.read_bytes()
    eq('C%s SHA'%i,sha(b),pin)
    return b
def self_check():
    eq('script',sha(Path(__file__).read_bytes()),sys.argv[1])

import re,ast
from collections import defaultdict
self_check()
raw=(here/'records'/'calls_a.json').read_bytes()
eq('session log sha',sha(raw),sys.argv[2])
j=json.loads(raw.decode('utf-8-sig'))
calls=j['ops']
print('SOURCE',j['origin'],'call range',1,len(calls))
paths=defaultdict(set)
normalize=lambda p:p.replace('/','\\')
def add(n,p,how):paths[normalize(p)].add('%02d %s'%(n,how))
def get(i):return j['lookup'][str(i)]
danger=r'(?im)(?:^|[\s|;&])(?:remove-item|clear-content|move-item|copy-item|set-content|out-file|del|rm|mv|rmdir|rd|erase|unlink|ren|git|ssh|scp|sftp|rsync|sudo|start-process|stop-process|taskkill|kill|curl|Invoke-WebRequest|Invoke-Expression|iex|tee-object)(?:\s|$)|(?:^|\s)(?:>>?|<)(?:\s|$)'
hits=0
for n,e in enumerate(calls,1):
    print('CALL',n,e.get('tag','add files'),e.get('exit','patch'))
    if 'add' in e:
        for p in e['add']:
            add(n,(j['child'] if n>=j['fromChild'] else j['local'])+'\\'+p,'add')
            print('NEW',p)
        continue
    cmd=e['cmd']
    for line in cmd.splitlines():
        pat=re.findall(danger,line)
        if pat:
            hits+=1
            print('REVIEW',n,pat,line)
        for p in re.findall(r"'([^']+)'",line):
            if '\\' in p and not p.startswith(('^','(')) and (p.startswith(j['local']) or p.startswith(('C:\\','cl'))):
                add(n,p,'shell')
    for i in j['nested'].get(str(n),[]):
        add(n,get(i),'nested')
    for i in j['creates'].get(str(n),[]):
        add(n,get(i),'receipt')
print('GATE BLOCKED BEFORE READ ONLY',j['refused_before_read'])
print('V8 local display incident retained in log',j['local_display']['first'])
print('SHELL lines for human review',hits)
for i in (11,503,504,506,527,530,536,539,546,548,552,562,565,568,569,570,571,572,574,201,304):
    p=Path(get(i))
    print('EXECUTED HELPER',p)
    tree=ast.parse(p.read_bytes())
    for node in ast.walk(tree):
        if isinstance(node,ast.Call):
            name=ast.unparse(node.func)
            if name.split('.')[-1] in {'run','open','system','send','connect','unlink','rmdir','remove','kill','Popen','write_bytes','write_text','rename','replace','rmtree','exec','eval','run_path','compile'}:
                print('REVIEW_PY',i,node.lineno,name)
print('Omitted automated visibility: Python standard library, gate internals and automatic sibling checks, in-memory V8, scanner and final packaging after cutoff. See handoff.')
index={normalize(s):k for k,s in j['lookup'].items()}
tsv=here/'records'/'premises_a.tsv'
with tsv.open('x',encoding='utf-8',newline='') as out:
    out.write('class\tdependent_section\tid\tpath\toperations\n')
    for p,ns in sorted(paths.items()):
        key=index.get(p,'-')
        i=int(key) if key!='-' else -1
        labels=[s for s,ids in j['premises'].items() if i in ids]
        role='前提' if labels else ('工具' if i in j['tools'] or p.startswith(j['local']) else '背景')
        out.write('\t'.join([role,','.join(labels) or '-',key,p,' / '.join(sorted(ns))])+'\n')
print('premises',len(paths),sha(tsv.read_bytes()))
print('execution surface',[(n,c.get('tag','')) for n,c in enumerate(calls,1)
                           if c.get('cmd','').lower().startswith('python ')])
print('nonzero shell exits',[(n,c['exit']) for n,c in enumerate(calls,1) if c.get('exit',0)!=0])
self_check()
eq('session log sha after',sha((here/'records'/'calls_a.json').read_bytes()),sys.argv[2])
