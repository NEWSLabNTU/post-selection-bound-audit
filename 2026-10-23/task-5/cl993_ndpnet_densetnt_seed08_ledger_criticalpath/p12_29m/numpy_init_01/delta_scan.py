"""29M r2 delta only: Codex commands, named premises, two new executable sources.
No execution of any older code. No interpretation of the previous scan.
"""
import ast
import json
import re
from pathlib import Path
from hashlib import sha256

D=Path(__file__).resolve().parent


def check(k,g,w):
    print(k,'observed=',g,'expected=',w,flush=True)
    if g!=w:
        raise ValueError(k)


b=(D/'records/visible.json').read_bytes()
check('transcript',sha256(b).hexdigest(),'f5c826c39262f816be4713f55992ebc4f0f3d2f6e088fbe2bdf8f8032df448c2')
log=json.loads(b)
print(log['source'])
check('commands',[i for i,c in log['commands']],list(range(1,9)))
check('fixed runner',[i for i,c in log['commands'] if '[launcher]' in c],[4,7])
check('command 4',"Invoke-DenseMLocal 'step0' 'step0.py'" in log['commands'][3][1],True)
check('command 7',"Invoke-DenseMLocal 'accept' 'init_only.py'" in log['commands'][6][1],True)
check('writer','[IO.FileMode]::CreateNew' in log['prefixes']['exclusive-writer'],True)
rules=r"(?i)(?<![\w-])(?:rm|del|rd|erase|rmdir|unlink|mv|move|cp|copy|ren|rename|remove-item|move-item|copy-item|set-content|clear-content|out-file|rename-item|set-acl|icacls|chmod|chown|sudo|taskkill|stop-process|kill|pkill|shutdown|start-process|ssh|sftp|scp|rsync|curl|wget|invoke-webrequest|invoke-restmethod|invoke-command|invoke-expression|git\s+(?:clean|reset|push|restore|revert|checkout)|-force)(?![\w-])|::(?:delete|move|copy|writeall\w+|replace)\s*\(|(?<![0-9])>>?"
for i,c in list(log['prefixes'].items())+log['commands']:
    check('shell '+str(i), re.findall(rules,c), [])
    check('listing '+str(i),re.findall(r'(?i)(?:Get-ChildItem|-Recurse|Get-Acl|Set-Acl)',c),[])
for name,want in [('init_only.py','bfe6b01c384c704c52b20a0a8e3350cf11649e308b9ba998d55ab3d93227727e'),('step0.py','cca126bc7cebc7997f1ba7a4daa797381c55a0eeafd020e9f4f609effad308eb')]:
    data=(D/name).read_bytes()
    check('source '+name,sha256(data).hexdigest(),want)
    root=ast.parse(data)
    direct=[]
    for node in ast.walk(root):
        if not isinstance(node,ast.Call):
            continue
        f=ast.unparse(node.func)
        if f.rsplit('.',1)[-1] in {'open','unlink','remove','rename','replace','rmtree','write_text',
             'write_bytes','rmdir','write','mkdir','chmod','chown','system','exec','eval','send',
             'socket','push','connect','Popen','run','spawn','start','import_module','kill','urlopen',
             'glob','rglob','iterdir','listdir','scandir','run_path','setprofile','addaudithook'}:
            direct.append((node.lineno,f,ast.unparse(node)))
        if f.endswith(('.read_bytes','.exists')):
            print(name,'named reads',node.lineno,f)
    print(name,'calls needing context',direct)
    check(name+' external calls',[(n,f) for n,f,s in direct if f!='runpy.run_path'],[])
    if name=='init_only.py':
        check('entry expression',[s for n,f,s in direct],["runpy.run_path(str(SCRIPT), run_name='__main__')"])
        check('entry target',[ast.unparse(node.value) for node in root.body if isinstance(node,ast.Assign)
             and isinstance(node.targets[0],ast.Name) and node.targets[0].id=='SCRIPT'],["ORIGINAL / 'verify_m.py'"])
    else:
        check('no nested entry',direct,[])
for row in log['roles']:
    print(*row,sep='\t')
print(log['coverage'])
print('R2 DELTA SCAN PASS')
