"""Inventory of the exact local PC41 command record and static candidate. No wrapper execution."""
from pathlib import Path
from hashlib import sha256
import re,ast
d=Path(__file__).resolve().parent
def check(k,w,g):
    print(k,'expected',w,'observed',g,file=f,flush=True)
    if type(g)!=type(w) or w!=g:raise SystemExit(2)
def get(p,h):
    b=p.read_bytes()
    check(p.name+' same source',True,sha256(b).hexdigest()==h)
    return b
pat=re.compile(r'(?i)(?:\b(?:rm|rmdir|mv|del|ri|remove-item|clear-content|move-item|move|ren|rename-item|set-content|add-content|out-file|set-acl|icacls|ssh|scp|curl|start-process|stop-process|kill|unlink|rename|replace|rmtree|delete|subprocess|exec|eval)\b|>\s*\w|CreateNew|WriteAllLines|New-Item|-Recurse|Get-ChildItem)')
def hits(k,s):print(k,'scan',sorted(set(x.group() for x in pat.finditer(s))),file=f)
with (d/'records/audit.txt').open('x',encoding='utf8',newline='\n') as f:
    rows=get(d/'records/commands.tsv','e1b83316608cc5f49ee953a77725e27772b2e674e563c51f2ada88f81bac497a').decode().splitlines()
    print(rows[0],file=f)
    hits('prefix',rows[1])
    commands=[x.split('\t',3) for x in rows[2:]]
    check('PC41 indices',list(range(66,71))+list(range(76,91)),[int(x[0][1:]) for x in commands])
    check('retained nonzero',[],[x[0] for x in commands if x[1]!='0'])
    for k,ret,role,cmd in commands:
        print(k,role,'rc',ret,file=f)
        hits(k,cmd)
    named=['check_order.py','supervisor41_final.py','writer41.py','parent41_final.py','sample41_final.py','paper41.py']
    for p in named:
        tree=ast.parse((d/p).read_bytes())
        items=sorted((x.lineno,ast.unparse(x.func)) for x in ast.walk(tree) if isinstance(x,ast.Call))
        print(p,'relevant calls',[(i,n) for i,n in items if any(w in n.lower() for w in ('open','recv','write','save','send','remove','replace','move','rename','own','unlink','exec','eval','chmod','start','spawn','subprocess','_sub','socket','token','child','enter','link','glob','walk','read','put','rmdir','duplicate','launch'))],file=f)
    # Text composition solely for independent review, no executable written.
    src=get(d.parents[1]/'cl131_post_seed2_tools/phase_b/ssh_log.py','a921bbcccfaa8e6647291d72f8651666ff7786c9a075389d73f832d0a3abe3a2').decode().splitlines(keepends=False)
    patch=get(d/'WRAPPER41.diff.txt','c81ddc1ee2dda4bf55810ccd92d5618e5726a2c8be700abb9d5790aaeeb6c66b').decode().splitlines()
    pos=0; edited=[]
    for line in patch[2:]:
        if line.startswith('@@ '):
            at=int(line.split()[1][1:].split(',')[0])-1
            edited+=src[pos:at];pos=at
            continue
        if line[0] in '- ':
            if line[1:]!=src[pos]:raise ValueError('patch context')
            pos+=1
        if line[0] in '+ ':edited.append(line[1:])
    edited+=src[pos:]
    writer=get(d/'writer41.py','110596605aed98af645e90671f31422aae8b930ebf6654277a2cbd25a2e1b363')
    b=writer+b'\n'+('\n'.join(edited)+'\n').encode()
    tr=ast.parse(b)
    check('one unchanged textual transport',1,b.count(b'subprocess.run('))
    check('exact transport in text',True,('\n'.join(src[43:52])+'\n').encode() in b)
    check('paired reader hook names',['admit41','bound_request41','deposit41','preload41'],sorted(n.name for n in tr.body if isinstance(n,ast.FunctionDef) and n.name.endswith('41')))
    print('static review composition (not built on disk, not authorized)',sha256(b).hexdigest(),file=f)
    print('No live file search. Administrative scan limited to explicit local commands, review text and fixture programs.',file=f)
