
from pathlib import Path
import hashlib,difflib
d=Path(__file__).resolve().parent.parent
old=d/'DRAFT_CONTRACT_R3_20261211.md'
prev=d/'DRAFT_CONTRACT_R3_20261212_r2a.md'
o=d/'DRAFT_CONTRACT_R3_20261212_r2b.md'
diff=d/'DIFF_CL1026_CONTRACT_R3_DRAFT_1_TO_2_r2b.diff'
def sha(x): return hashlib.sha256(x.read_bytes()).hexdigest()
assert sha(prev)=='25bf81770e831f6867dc6870a18544d93843c5b076d62981b647677731c00b2f'
a=prev.read_text(encoding='utf-8')
changes=[
("噪声排在主线之后 | T1–T3 [C57][C58]","噪声生产接主账本生产；另读 | T1–T3 [C57][C58][C210]"),
("Noise products are produced after the main readings and read in a separate read per seed","Noise products are produced after main-ledger production no longer holds a card, whether or not its main readings are available, and scored in a separate authorized read per seed"),
("Noise products follow the main readings and are read separately (T1–T3) [C57][C58]","Noise production follows main-ledger production and may precede the main read; scoring uses a separate authorized access (T1–T3) [C57][C58][C210]"),
("理由：噪声已排到主线之后 [C202]","理由：主读取不等噪声产物 [C202]"),
]
for x,y in changes:
    assert a.count(x)==1,x
    a=a.replace(x,y)
if o.exists() or diff.exists():raise SystemExit('output exists')
o.write_bytes(a.encode('utf-8'))
diff.write_bytes(''.join(difflib.unified_diff(old.read_text(encoding='utf-8').splitlines(keepends=True),a.splitlines(keepends=True),fromfile=old.name,tofile=o.name)).encode('utf-8'))
for f in (o,diff):print(f,sha(f),sep='\n')
