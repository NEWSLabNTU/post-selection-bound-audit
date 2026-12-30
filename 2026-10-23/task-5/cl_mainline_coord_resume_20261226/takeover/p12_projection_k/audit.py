from pathlib import Path
import re,hashlib,json
D=Path(__file__).resolve().parent
ops=[json.loads(s) for s in (D/'records/commands.jsonl').read_text(encoding='utf8').splitlines()]
terms=re.compile(r'(?i)(?<![\w.-])(?:rm|del|rmdir|remove-item|move-item|erase|unlink|rmtree|git\s+(?:push|reset|clean)|kill|stop-process|truncate|ssh|scp|curl|wget|sudo)(?![\w.-])')
print('Original Codex PC thread 01a2bfb9-555c-7b51-8789-c5d12a65da5b turn 01a2bfd1-cabf-71c1-9624-e37c76884836, complete through first test and post-run hashes. Later audit commands, local handoff checks and thread read are tooling.')
for i,(eid,t,rc,cmd) in enumerate(ops,1):
    purpose='premise 1 projection and producer files' if i<=4 else 'tooling prior test scaffolding' if i==5 else 'premise 2 validation and 3 timings'
    print(i,eid,purpose,t,rc,'terms',terms.findall(str(cmd)))
print('Commands and edit paths, expected 10 unique, observed',len(ops),len(set(o[0] for o in ops)))
assert len(ops)==len(set(o[0] for o in ops))==10
print('Scope: AB_29J_STAGE only, 5 named sources, previous integer-bin variant, projection candidate. Exact16, plane, blocks, reduce evaluated in memory. Book16 import stub fails on use. paired_h static only. No remote command. No missing named local input. Environment, skills, v4 discipline and v6 instructions are context. Python, NumPy and predecessor audit script are tooling.')
for f in ('PLAN.txt','plane_29d.py','test_projection.py','records/test.txt','records/pre.txt','records/post.txt','records/projection.diff','records/commands.jsonl','audit.py'):
    print(f,hashlib.sha256((D/f).read_bytes()).hexdigest())
