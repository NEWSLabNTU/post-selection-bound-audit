
from pathlib import Path
import hashlib,difflib
d=Path(__file__).resolve().parent.parent
old=d/'DRAFT_CONTRACT_R3_20261211.md'
prev=d/'DRAFT_CONTRACT_R3_20261212_r2b.md'
o=d/'DRAFT_CONTRACT_R3_20261212_r2c.md'
diff=d/'DIFF_CL1026_CONTRACT_R3_DRAFT_1_TO_2_r2c.diff'
def sha(x): return hashlib.sha256(x.read_bytes()).hexdigest()
assert sha(prev)=='2646302cb5982e45ad48b2e73a742cbbd8feeefbab3c05c9f3da8f16176b47ba'
a=prev.read_text(encoding='utf-8')
x="If only N1b qualifies as high, its √31-larger displacement prevents attributing the contrast to direction count. [C210][C212]"
assert a.count(x)==1
a=a.replace(x,"[C210][C212] “"+x.split(" [C210]")[0]+"”")
if o.exists() or diff.exists():raise SystemExit('output exists')
o.write_bytes(a.encode('utf-8'))
diff.write_bytes(''.join(difflib.unified_diff(old.read_text(encoding='utf-8').splitlines(keepends=True),a.splitlines(keepends=True),fromfile=old.name,tofile=o.name)).encode('utf-8'))
for f in (o,diff):print(f,sha(f),sep='\n')
