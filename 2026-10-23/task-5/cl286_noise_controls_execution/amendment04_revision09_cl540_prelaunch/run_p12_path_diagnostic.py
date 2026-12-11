"""Read-only diagnostic permitted by Note02; preserve both SSH commands and local source evidence."""
from pathlib import Path
import ast,hashlib,json,subprocess,time
C=Path(__file__).resolve().parent;R=C/'records';B=C.parent
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def save(n,v):
    with (R/n).open('x',encoding='utf-8') as f:json.dump(v,f,indent=2)
source=B/'amendment04_revision09_candidate_r1/amendment04/cl286_roles.py';body=source.read_text(encoding='utf-8');lines=body.splitlines()
node=next(n for n in ast.walk(ast.parse(body)) if isinstance(n,ast.FunctionDef) and n.name=='ledger_path')
save('p12_path.source.json',dict(path=str(source),sha256=sha(source),line=node.lineno,source='\n'.join(lines[node.lineno-1:node.end_lineno])))
scripts=[Path(__file__),C/'p12_path_diagnostic.py'];before={str(p):sha(p) for p in scripts};save('p12_path.before.json',dict(at=time.time(),scripts=before))
prefix=[r'C:\Windows\System32\OpenSSH\ssh.exe','-T','-o','BatchMode=yes','-o','StrictHostKeyChecking=yes','-o','ConnectTimeout=30','thsxw@10.4.42.241']
py='/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python'
for name,remote,data in [('p12_path_nvidia','nvidia-smi',None),('p12_path_raw',py+' -B -',(C/'p12_path_diagnostic.py').read_bytes())]:
    argv=prefix+[remote];save(name+'.argv.json',dict(argv=argv))
    with (R/(name+'.stdout.txt')).open('xb') as out,(R/(name+'.stderr.txt')).open('xb') as err:proc=subprocess.run(argv,input=data,stdout=out,stderr=err,timeout=90)
    save(name+'.exit.json',dict(at=time.time(),rc=proc.returncode))
    if proc.returncode:raise RuntimeError(name+' rc='+str(proc.returncode))
after={str(p):sha(p) for p in scripts};save('p12_path.after.json',dict(at=time.time(),scripts=after,unchanged=before==after))
print((R/'p12_path_raw.stdout.txt').read_text(encoding='utf-8'))
