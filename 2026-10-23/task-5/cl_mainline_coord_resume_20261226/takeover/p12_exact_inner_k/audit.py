from pathlib import Path
import re,hashlib,json
D=Path(__file__).resolve().parent
ops=[json.loads(s) for s in (D/'records/commands.jsonl').read_text(encoding='utf8').splitlines()]
terms=re.compile(r'(?i)(?<![\w.-])(?:rm|del|rmdir|remove-item|move-item|erase|unlink|rmtree|git\s+(?:push|reset|clean)|kill|stop-process|truncate|ssh|scp|curl|wget|sudo)(?![\w.-])')
print('Original Codex PC thread 01a2bfb9-555c-7b51-8789-c5d12a65da5b turn 01a2bfcd-0252-74f2-b3d3-7596cd209071, complete through first test and post-run hashes. Later audit commands, local handoff checks and thread read are tooling.')
for i,(eid,t,rc,cmd) in enumerate(ops,1):
    purpose='premise 1 algorithms' if i<=3 else 'context release' if i==4 else 'premise 1 implementation' if i<=7 else 'premise 2 validation and 3 timings'
    print(i,eid,purpose,t,rc,'terms',terms.findall(str(cmd)))
print('Commands and edit paths, expected 12 unique, observed',len(ops),len(set(o[0] for o in ops)))
assert len(ops)==len(set(o[0] for o in ops))==12
print('Scope: AB_29J_STAGE only, 5 named sources, candidate. Exact16, plane, blocks, reduce evaluated in memory. Book16 import stub fails on use. paired_h static only. No remote command. No missing named local input. Environment, skills, v4 discipline and v6 instructions are context. Python, NumPy and predecessor audit script are tooling.')
for f in ('PLAN.txt','plane_29d.py','test_inner.py','records/test.txt','records/pre.txt','records/post.txt','records/inner.diff','records/commands.jsonl','audit.py'):
    print(f,hashlib.sha256((D/f).read_bytes()).hexdigest())
