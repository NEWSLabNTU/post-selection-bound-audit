from pathlib import Path
from hashlib import sha256
d=Path(__file__).resolve().parent
for f in [d/'CLAIMS_HQ_EVIDENCE_20261226.txt',d/'HQ_EVIDENCE_20261226.md',Path('cl958_reviewer_tools_v6/r3/commit_gate.py')]:
    print(f.name,sha256(f.read_bytes()).hexdigest())
    for n,l in enumerate(f.read_text(encoding='utf-8-sig').splitlines(),1):
        if (f.suffix=='.txt' and l.startswith(('flags:','line 88','RESULT:'))) or (f.suffix=='.md' and 86<=n<=89) or (f.suffix=='.py' and (l.startswith('EXPECT') or 'tags =' in l or 202<=n<=205)):print(n,l)