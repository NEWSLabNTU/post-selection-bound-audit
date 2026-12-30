from pathlib import Path
import json,hashlib,re
D=Path(__file__).resolve().parent
ops=[json.loads(s) for s in (D/'records/commands.jsonl').read_text().splitlines()]
terms=re.compile(r'(?i)(?<![\w.-])(?:rm|del|rmdir|remove-item|move-item|erase|unlink|rmtree|git\s+(?:push|reset|clean)|kill|stop-process|truncate|ssh|scp|curl|wget|sudo)(?![\w.-])')
for i,(eid,t,rc,cmd) in enumerate(ops,1):
    purpose='premise 1 inputs' if i<=2 else 'premise 2 construction' if i<=8 else 'premise 3 local tests'
    print(i,eid,purpose,t,rc,'terms',terms.findall(str(cmd)))
print('original thread 01a2bfb9-555c-7b51-8789-c5d12a65da5b turn 01a2bfc6-f55d-76c0-9b99-72475d4b0028. Commands and edit paths. Build reads all 32 published names and SHA values from WF_29K_STAGE.tsv, independently checks WF_29K_RUNTIME.tsv and SSH wrapper. Uses predecessor AB template before local checks, only Bash -n -s and substitutes. No remote or live access. Build shell output was empty so item 8 reads file and pins without re-execution. Audit and audit sources are after this snapshot. No missing local prerequisite claimed.')
print('observed vs expected',len(ops),13,len(set(o[0] for o in ops)),13)
assert len(ops)==len(set(o[0] for o in ops))==13
for f in ['PLAN.txt','test_deploy.py','records/test.txt','records/pre.txt','records/build.txt','records/prebuild.txt','records/commands.jsonl','install.py.in','build.py','request.sh','FILES.tsv','audit.py']:
    print(f,hashlib.sha256((D/f).read_bytes()).hexdigest())
