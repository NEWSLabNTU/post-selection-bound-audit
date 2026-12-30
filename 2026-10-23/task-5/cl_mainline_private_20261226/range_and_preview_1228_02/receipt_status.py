from pathlib import Path
from hashlib import sha256
p=Path(r'cl_mainline_private_20261226\cl_dg_1227\JUDGEMENT_CODEX_RANGE_AND_PREVIEW_20261228.md')
print('only receipt names for user-specified stem in the named directory',p.parent)
for f in sorted(p.parent.glob('CLAIMS*'+p.stem+'*.txt')):
 s=f.read_text(encoding='utf-8-sig').splitlines()
 print('receipt',f.name,sha256(f.read_bytes()).hexdigest(),s[-1])
 print('expected exact user-supplied digest dcfe90e9f3acbcb4d8a60cfdca0642480e5793f7e01aa62f51937da8a393b200')
 for i,x in enumerate(s):
  if i<5 or i>len(s)-6 or 'dcfe90e9f3acbcb4d8a60cfdca0642480e5793f7e01aa62f51937da8a393b200' in x or any(z in x.lower() for z in ['refuse','mismatch','does not','flag','missing']):print(i+1,x[:400])