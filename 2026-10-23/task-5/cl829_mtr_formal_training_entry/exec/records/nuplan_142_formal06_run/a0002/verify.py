import hashlib,re,json
from pathlib import Path
d=Path('cl858_handoff_wayformer_review_4/nuplan_142_short/formal_06/recovery_a0002')
s=(d/'RELEASE_DISPATCH_NUPLAN_06_A0002.md').read_text(encoding='utf-8-sig')
for id,p,h in re.findall(r'^(C\d+) \| (?:sha|exec) \| (.+?) \| ([0-9a-f]{64})\s*$',s,re.M):
 a=hashlib.sha256(Path(p).read_bytes()).hexdigest()
 print(id,p,h,a,flush=True)
 if h!=a:raise ValueError(id)
