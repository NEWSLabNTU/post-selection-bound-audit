from pathlib import Path
import re
b=(Path(__file__).parent/'records/ndp_s5_cost_model02.txt').read_bytes()
print(b[:8])
lines=b.decode('utf-16' if b[:2] in (b'\xff\xfe',b'\xfe\xff') else 'utf-8-sig').splitlines()
for i,s in enumerate(lines,1):
    print(i,repr(s[:48]),re.findall(r'\d+\.\d+',s))
