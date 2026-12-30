from pathlib import Path
import hashlib,re,sys
def ck(a,b):
    print('script observed=',a,'expected=',b,flush=True)
    if a!=b:raise SystemExit(1)
def own():ck(hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),sys.argv[1])
own()
s=Path(r"C:\Users\12254\.codex\sessions\2026\12\14\rollout-2026-12-14T20-15-59-01a2747b-2e5c-7e52-aacc-9b289c34a491.jsonl")
print('Own Codex source only. P06 start_evidence_pc01 component names or administrative citations only.')
seen=set()
if s.is_file():
    with s.open('r',encoding='utf-8') as inp:
        for i,line in enumerate(inp,1):
            if 'start_evidence_pc01' not in line: continue
            for v in re.findall(r'start_evidence_pc01[/\\]+([A-Za-z0-9_.-]+\.(?:py|md|in|txt))\b',line):
                if v not in seen and (v.endswith('.py') or v.endswith('.md') or v.startswith('CLAIMS')):
                    seen.add(v)
                    print(i,v)
print('Existing administrative and software names seen',len(seen))
own()
