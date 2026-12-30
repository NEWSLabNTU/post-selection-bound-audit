"""Only print inputs and the original order statistics of our constructed vector."""
from pathlib import Path
from fractions import Fraction as F
p=Path(__file__).resolve().parent
src=(p/'audit.py').read_text('utf-8-sig').splitlines()
print('raw original fragment',*src[36:50],sep='\n')
print('original tool output',*(p/'records'/'audit.txt').read_text('utf-8-sig').splitlines()[-9:],sep='\n')
top=F('6.147');d=[top]*3+[F('2.721')]*97
H=[F('87.5')]*3+[F('88.489')]*94+[F('89.478')]*3
for h in (H,H[::-1]):
    ratios=sorted(v/u for v,u in zip(d,h))
    h0=F(39,40)*(len(h)-1)
    print('positions, weight',len(h),float(h0),int(h0),int(h0)+1,float(h0-int(h0)))
    print('adjacent order statistics',ratios[int(h0)],ratios[int(h0)+1])
    print('interpolated',float(ratios[int(h0)]+(h0-int(h0))*(ratios[int(h0)+1]-ratios[int(h0)])))
