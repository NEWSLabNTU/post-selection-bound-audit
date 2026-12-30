"""Codex memory transfer ledger for this specific increment only."""
import re, ast, json
from hashlib import sha256
from pathlib import Path
d = Path(__file__).resolve().parent
r = d / 'records'
with (r/'scan28.txt').open('x', encoding='utf8') as f:
    def check(k, expected, observed):
        print(k, 'expected', expected, 'observed', observed, file=f, flush=True)
        if expected != observed or type(expected) != type(observed):
            raise ValueError(k)

    raw = (r/'trace28.jsonl').read_bytes()
    check('capture', '9ed60023443eaf55f580b53670309a1d2f7d8ddfadbc82cced9516b979b7ed09', sha256(raw).hexdigest())
    prefix, *rows = [json.loads(s) for s in raw.decode('utf8').splitlines()]
    check('range', list(range(1,17)), [x['n'] for x in rows])
    check('exits', [0]*16, [x['rc'] for x in rows])
    sources = {"custody28.py":"affe56e774b1148f2c4cc1ef657bf7a9c04337a9f93318fe0ec15edc3ba9214c","direct28.py":"0c03c48a7d8286dfa0a253976787eca8eb199bfafaf85187f242b0b23bbb5d6e","PRECHECK_DELTA.txt":"42bec352abc5862ce22221fd0d43ceb292f0f9dd28e49c29b367a6e59ac7a333","direct28_final.py":"2f33162562674ff46400d0df35fc34b05b4550f24f6c1cfe5ce5b3eecfa4a273","check28.py":"7bf303dec6b2d15e0ad020a97af2253486cb29c3c3a56f06c2007cc19abbd277","PLAN28.md":"259ed64aeb39f13182b9ac6aabd5a7fc9b074631b4cd032bcd1a25d5639a5f8d"}
    check('new source list',list(sources),[x['rewritten_source'] for x in rows if x['rewritten_source']])
    danger = re.compile(r'(?i)(?<![\w.-])(?:remove-item|clear-content|set-content|add-content|copy-item|move-item|rename-item|stop-process|start-process|rm|rmdir|rd|del|mv|erase|unlink|taskkill|kill|sudo|chmod|icacls|set-acl|ssh|scp|rsync|push|git|invoke-expression|invoke-webrequest|curl|wget|iex)(?=[\s;()]|$)|(?:>>?)|\.delete\(')
    tail = re.compile(r'(?i)new-item|createnew|\.write\(|\.replace\(|\bpython\b')
    print('Commands below are the exact shell prefix plus bodies, with here-docs referenced separately.', file=f)
    print('prefix',prefix['prefix'],file=f)
    for x in rows:
        i,c,p = x['n'],x['cmd'],x['rewritten_source']
        print(i,x['reason'],c,file=f)
        if p:
            data = (d/p).read_bytes()
            check('body '+p,sources[p],sha256(data).hexdigest())
            check('source marker',1,c.count('<<<TEXT>>>'))
            original = c.replace('<<<TEXT>>>', data.decode('utf8').rstrip('\n'))
            print('reconstructed UTF8 SHA',sha256((prefix['prefix']+original).encode('utf8')).hexdigest(),file=f)
            c=c.replace('<<<TEXT>>>','')
        print('Review creation, string edits and interpreter',i,tail.findall(c),file=f)
        check('shell destructive/remote '+str(i),[],danger.findall(prefix['prefix']+c))
    for p in sources:
        if not p.endswith('.py'):
            continue
        tree=ast.parse((d/p).read_bytes())
        calls=sorted((x.lineno,ast.unparse(x.func)) for x in ast.walk(tree) if isinstance(x,ast.Call))
        print('Full syntactic call inventory',p,calls,file=f)
        check(p+' direct deletion, permission changes, remote or process launch',[],
              [(i,c) for i,c in calls if c.split('.')[-1] in
               {'remove','unlink','rmtree','rmdir','rename','chmod','chown','SetSecurityInfo',
                'run','Popen','system','startfile','socket','connect','send','spawn','kill','terminate'}])
    print('Execution: only check28.py executed. Its REFS list covers all external inputs; prior source references use exact names.',file=f)
    print('Bound definitions: original supervisor API, its handles pre-writer part and custody28. No calls to supervise or the public receipt application.',file=f)
    print('No server action or historical log. No claim of coverage for unexecuted future handoff or outside commands.',file=f)
    print('PASS',file=f)
