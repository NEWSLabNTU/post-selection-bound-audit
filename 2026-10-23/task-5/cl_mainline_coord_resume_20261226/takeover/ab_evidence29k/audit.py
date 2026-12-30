from pathlib import Path
from hashlib import sha256
import re,json,sys
here=Path(__file__)
def check(name,seen,expected):
    print(name,'observed',seen,'expected',expected)
    if seen!=expected: raise ValueError(name)
check('self',sha256(here.read_bytes()).hexdigest(),sys.argv[1])
commands=(here.parent/'records/commands.jsonl').read_bytes()
check('commands',sha256(commands).hexdigest(),sys.argv[2])
ops=list(map(json.loads,commands.decode('utf-8-sig').splitlines()))
roles=['tools,owner','premise 0','premise 1-3','premise 1,2','premise 1,2','premise 1','premise 1,2','premise 2,3','premise 2,3','premise 2,3','tool','tool','premise 0-3','tool']
check('distinct',len(set(r[0] for r in ops)),14)
check('count',len(ops),len(roles))
pattern=r'(?i)(?<![\w.-])(?:rm|del|rmdir|remove-item|clear-content|move-item|erase|unlink|rmtree|git\s+(?:push|reset|clean)|kill|stop-process|truncate|ssh|scp|curl|wget|sudo|set-content)(?![\w.-])'
for n,(role,op) in enumerate(zip(roles,ops),1):
    ident,kind,rc,cmd=op
    print(n,role,ident,kind,rc,'matches',re.findall(pattern,str(cmd)))
print('1 cache and tools, 2 header, identities, index and shard format, 3 folds and features.')
print('Metadata from current subthread through command 14 only. Own scanner, audit generation/readback added later. No site or shell calls in embedded Python.')
check('self after',sha256(here.read_bytes()).hexdigest(),sys.argv[1])
