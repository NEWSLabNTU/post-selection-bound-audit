from pathlib import Path
import re
base=Path(__file__).resolve().parent
t=(base.parents[1]/'cl1329_keyan11/b2_1226/deliv/B2_BATCH1_NULL_SEC2_ANSWERS_20261226.md').read_text(encoding='utf-8-sig').splitlines()
for n in [113,114,115,116,117,118,120]:
 print(n,t[n-1])
print(re.findall(r'0[.]\d+',t[119]))
for i,line in enumerate((base/'after_consult.py').read_text(encoding='utf-8-sig').splitlines(),1):
 if 73<=i<=100: print(i,line)
for line in (base/'records/after_consult.txt').read_text(encoding='utf-8-sig').splitlines():
 if any(w in line for w in ('3way','majorant','vertices','affine','ValueError')):print(line)