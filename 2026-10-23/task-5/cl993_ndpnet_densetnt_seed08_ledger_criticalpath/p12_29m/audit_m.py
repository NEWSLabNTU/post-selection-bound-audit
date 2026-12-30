"""Read only the visible command transcript and ordinary PC code for 29M."""
import ast
import json
import hashlib
import re
from pathlib import Path
HERE=Path(__file__).resolve().parent

def check(key, observed, expected):
    print(key, 'observed=',observed,'expected=',expected,flush=True)
    if observed!=expected:
        raise ValueError(key)

def source(name,want):
    b=(HERE/'records'/name).read_bytes()
    check(name,hashlib.sha256(b).hexdigest(),want)
    return json.loads(b)

a=source('cut_a.json','bd15b65e6561082199e286d40501db276e44df1a321e84ad1258f49bf67febd3')
b=source('cut_b.json','e3f026632766fe71706d5fbb31f1ef83fbfebf058c14a454b35e0d53ca8b3d14')
log=source('roles_m.json','ac2098b000b8035a99e8284b2ac1e056041b0d6c15f9e7937d574036b590bd96')
print(log['source'])
ops=a+b
check('numbering',[x['n'] for x in ops],list(range(1,45)))
check('exits nonzero',[(x['n'],x['exit']) for x in ops if x['exit']],[(35,1)])
check('execution numbers',[x['n'] for x in ops if '[runner' in x['cmd']],[30,35,37,44])
check('directory list', [x['n'] for x in ops if 'Get-ChildItem' in x['cmd']], [10])
rules=r"(?i)(?<![\w-])(?:rm|del|rd|erase|rmdir|unlink|mv|move|cp|copy|ren|rename|remove-item|move-item|copy-item|set-content|clear-content|out-file|rename-item|set-acl|icacls|chmod|chown|sudo|taskkill|stop-process|kill|pkill|shutdown|start-process|ssh|sftp|scp|rsync|curl|wget|invoke-webrequest|invoke-restmethod|invoke-command|invoke-expression|git\s+(?:clean|reset|push|restore|revert|checkout)|-force)(?![\w-])|::(?:delete|move|copy|writeall\w+|replace)\s*\(|(?<![0-9])>>?"
for key,cmd in list(log['prefixes'].items())+[(x['n'],x['cmd']) for x in ops]:
    check('shell '+str(key),re.findall(rules,cmd),[])
    if '-Recurse' in cmd:
        raise ValueError('unexpected recursive listing')
check('create-only','[IO.FileMode]::CreateNew' in log['prefixes']['write-new'],True)
for path in ('basis_m.py','verify_m.py','fixture_m.py','dense_m.py','raw_environment_m.py',
             'env39_m/check_env.py','runtime_m.py'):
    tree=ast.parse((HERE/path).read_text(encoding='utf-8'))
    hits=[]
    for node in ast.walk(tree):
        if isinstance(node,ast.Call):
            f=ast.unparse(node.func)
            tail=f.rsplit('.',1)[-1]
            if tail in {'unlink','remove','rmdir','rmtree','open','write_bytes','write_text','write',
                        'read_bytes','read_text','mkdir','rename','replace','chmod','chown','kill','start',
                        'exec','eval','system','run','Popen','spawn','connect','socket','urlopen','send',
                        'push','setprofile','addaudithook','stat','glob','rglob','listdir','scandir'}:
                hits.append((node.lineno,f,tail))
    print(path,'names requiring context',hits)
    # Read-only named source, administrative output, runtime identity or immutable setup.
    # run = verify_m.run; suite.run in the unused draft is not an execution.
    # list operations are never applied to a filesystem.
    safe={'basis_m.py':{'read_bytes'},'dense_m.py':{'read_bytes'},
          'raw_environment_m.py':{'read_text'},'runtime_m.py':{'read_bytes'}}
    check(path,[(i,f) for i,f,t in hits
                if t not in safe.get(path,set())
                and not (path=='verify_m.py' and f in ('run','sys.setprofile','sys.addaudithook'))
                and not (path=='env39_m/check_env.py' and f=='suite.run')],[])
print('inventory')
for row in log['files']:
    print(*row,sep='\t')
print(log['dir_names_only'])
print('probed alternatives only, actual source used as listed',log['unavailable'])
print(log['tail'])
print('LOCAL CMD SCAN PASS')
