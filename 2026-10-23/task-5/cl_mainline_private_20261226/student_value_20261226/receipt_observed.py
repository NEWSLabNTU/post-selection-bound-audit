from pathlib import Path
from hashlib import sha256
p=Path('cl_mainline_second_use_20261226/CLAIMS_DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5_SUPP02_r3_SWAP_WEIGHT_AND_STUDENT.txt')
for f in sorted(p.parent.glob(p.stem+'*.txt')):
    print(f.name,sha256(f.read_bytes()).hexdigest())
    l=f.read_text(encoding='utf-8-sig').strip().splitlines()
    for i,row in enumerate(l,1):
        if i<=2 or row.startswith('C13 ') or i>len(l)-3:print(i,row)
print('reference only', 'd6b68d69092fa996b254358cff3eb0d5f82fc554fb43e469fb4761f4a883f0b5')