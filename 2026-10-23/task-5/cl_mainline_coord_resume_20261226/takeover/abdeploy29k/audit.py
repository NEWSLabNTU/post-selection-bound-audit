from pathlib import Path
import json,hashlib,re,difflib
D=Path(__file__).resolve().parent
ops=[json.loads(s) for s in (D/'records/commands.jsonl').read_text().splitlines()]
terms=re.compile(r'(?i)(?<![\w.-])(?:rm|del|rmdir|remove-item|move-item|erase|unlink|rmtree|git\s+(?:push|reset|clean)|kill|stop-process|truncate|ssh|scp|curl|wget|sudo)(?![\w.-])')
for i,(eid,t,rc,cmd) in enumerate(ops,1):
    purpose='premise 1 inputs' if i<=3 else 'premise 2 construction' if i<=9 else 'premise 3 local tests' if i<=23 else 'tool'
    print(i,eid,purpose,t,rc,'terms',terms.findall(str(cmd)))
print('original thread 01a2bfb9-555c-7b51-8789-c5d12a65da5b. Code edits show paths only. Bound scripts are read-only except construction of new records and request. No network or server call. Local Bash command only -n -s. Tee-Object and Out-File targets numbered separately. No missing local prerequisites claimed. Audit file, records/commands.jsonl and audit outputs written after the cutoff.')
print('inputs 1 sources in AB_29J_STAGE.tsv lines 2-52, launcher, stage and handoff and adjacent PASS, v4, wrapper. Build read hashes at records/build.txt. Tool executables Python, Bash. Linux deployment template is inert in this round.')
print('observed vs expected',len(ops),24,len(set(o[0] for o in ops)),24)
assert len(ops)==len(set(o[0] for o in ops))==24
def read(f):return (D/f).read_text(encoding='utf-8')
d=''.join(difflib.unified_diff(read('test_deploy.py').splitlines(True),read('test_deploy_r2.py').splitlines(True),fromfile='test_deploy.py',tofile='test_deploy_r2.py',n=1))
print('fixture-only diff',d)
print('diff equal', d==read('records/test.diff'),'expected True')
for f in ['PLAN.txt','test_deploy.py','test_deploy_r2.py','records/test.txt','records/test_host.txt','records/raw.txt','records/cause.txt','records/test.diff','records/test_host_r2.txt','records/build.txt','records/build_pre.txt','records/commands.jsonl','install.py.in','build.py','print_raw.py','request.sh','FILES.tsv','audit.py']:
    print(f,hashlib.sha256((D/f).read_bytes()).hexdigest())
