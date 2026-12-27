
from pathlib import Path
import hashlib,difflib
d=Path(__file__).resolve().parent.parent
old=d/'DRAFT_CONTRACT_R3_20261211.md'
prev=d/'DRAFT_CONTRACT_R3_20261212_r2.md'
o=d/'DRAFT_CONTRACT_R3_20261212_r2a.md'
diff=d/'DIFF_CL1026_CONTRACT_R3_DRAFT_1_TO_2_r2a.diff'
def sha(x): return hashlib.sha256(x.read_bytes()).hexdigest()
assert sha(prev)=='8e3153ca10a8223644bac9bc72652835ded006ae15e3e04f14d3d9fe4a5d8b7a'
a=prev.read_text(encoding='utf-8')
changes=[
("写于 2026-12-11 20:26，会话「NDPNet 和 DenseTNT 训练准备（2）」（执行方）","前稿由会话「NDPNet 和 DenseTNT 训练准备（2）」（执行方）起草"),
("If only N1b qualifies as high, its √31-larger displacement prevents attributing the contrast to direction count.\n","If only N1b qualifies as high, its √31-larger displacement prevents attributing the contrast to direction count. [C210][C212]\n"),
("status [C03][C39][C40][C41][C42][C43][C44] |","status [C03][C41][C42][C43][C44][C218] |"),
("C200 起的行只属本件，不进 r3","C200–C208 只属本件，不进 r3；最终正文实际引用的 C210–C218 按相同编号一并附上"),
("追加本件 claims 块里 C55–C103 各行，原样照录","追加本件 claims 块里 C55–C103 与最终正文引用的 C210–C218，原样照录"),
]
for x,y in changes:
    assert a.count(x)==1,x
    a=a.replace(x,y)
if o.exists() or diff.exists():raise SystemExit('output exists')
o.write_bytes(a.encode('utf-8'))
z=''.join(difflib.unified_diff(old.read_text(encoding='utf-8').splitlines(keepends=True),a.splitlines(keepends=True),fromfile=old.name,tofile=o.name))
diff.write_bytes(z.encode('utf-8'))
for f in (o,diff):print(f,sha(f),sep='\n')
