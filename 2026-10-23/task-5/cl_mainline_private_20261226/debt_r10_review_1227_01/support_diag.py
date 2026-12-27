from pathlib import Path
import hashlib
here=Path(__file__).parent
f=here/'support_split.py'
print(f.name,hashlib.sha256(f.read_bytes()).hexdigest())
for i,l in enumerate(f.read_text(encoding='utf8').splitlines(),1):
    if 21<=i<=38:print(i,l)
print((here/'records'/'support_split.txt').read_text(encoding='utf-8-sig'))
# raw inputs and components only at the first, last and midpoint of the same random sequence
src=f.read_text(encoding='utf8').split('    err.append(')[0]
exec(src+'\n    if i in (0,999,1999):print(i,"first frame two residuals",res[0][0,0],res[1][0,0],"E_Z length(u),length(u-v),difference",E(Z[:,None]*length(u)),E(Z[:,None]*length(u-v)),O)\n')