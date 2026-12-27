from base25 import *
import base64
z=mt/'cl1325_mt/supply25.py'
b=Y/'coord_r2/hp25.py'
assert h(z)=='d5893c678e3f2217601e8dc20bdd5c5a8c2b393de38ad1a3aad3cf59c548e07a'
raw={}
for p in (z,b):
 ast.parse(t(p))
 raw[p.name]=(h(p),base64.b64encode(p.read_bytes()).decode())
template=t(g(19).parent/'install_coord_hp_r2.sh')
lines=template.splitlines()
lines[13]="NAME = 'KEYAN10_CL1325_241_"+h(b)[:12]+"'"
lines[14]='RAW = '+repr(raw)
lines[26]="    need(set(RAW)=={'hp25.py','supply25.py'})"
assert 'for name' in lines[28] and lines[27].strip()=='files = {}'
s='\n'.join(lines)+'\n'
ast.parse(s.split("'COORD_ONLY'\n")[1].split('\nCOORD_ONLY')[0])
f=Y/'coord_r2/install25.sh'
put(f,s)
print(lines[13],h(f),h(b),h(z))
