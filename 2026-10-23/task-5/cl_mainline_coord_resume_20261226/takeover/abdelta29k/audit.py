from pathlib import Path
import json,hashlib,re
D=Path(__file__).resolve().parent
ops=[json.loads(s) for s in (D/'records/commands.jsonl').read_text().splitlines()]
terms=re.compile(r'(?i)(?<![\w.-])(?:rm|del|rmdir|remove-item|move-item|erase|unlink|rmtree|git\s+(?:push|reset|clean)|kill|stop-process|truncate|ssh|scp|curl|wget|sudo)(?![\w.-])')
for i,(eid,t,rc,cmd) in enumerate(ops,1):
    purpose='premise 1 continuity' if i==1 else 'premise 2 construction' if i<=7 else 'premise 3 local tests'
    print(i,eid,purpose,t,rc,'terms',terms.findall(str(cmd)))
print('original thread 01a2bfb9-555c-7b51-8789-c5d12a65da5b turn 01a2bfbf-162a-72d3-95ba-33cd23bed563. Commands and edit paths. Build locally reads only example, two new sources, original FILES.tsv and original wrapper. Local test uses only Bash -n -s and substitutes. No remote or live access. All output paths new. Audit sources and audit outputs after cutoff. No missing local prerequisites claimed.')
print('observed vs expected',len(ops),12,len(set(o[0] for o in ops)),12)
assert len(ops)==len(set(o[0] for o in ops))==12
for f in ['PLAN.txt','test.py','records/test.txt','records/pre.txt','records/build.txt','records/prebuild.txt','records/commands.jsonl','protocol.py','build.py','example.json','example_only/request.sh','example_only/FILES.tsv','audit.py']:
    print(f,hashlib.sha256((D/f).read_bytes()).hexdigest())
