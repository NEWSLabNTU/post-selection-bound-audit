from pathlib import Path
import math,sys
print(sys.version)
f=Path(__file__).with_name('boundary.py')
print(f.name)
for l in f.read_text(encoding='utf-8').splitlines()[41:44]:print(l)
z=3200
a=math.comb(z,z//2)
print('bits of central coefficient and float max exponent',a.bit_length(),sys.float_info.max_exp)
print('exact coefficient ratio then multiplication',a/(2**z),.5*(a/(2**z)))