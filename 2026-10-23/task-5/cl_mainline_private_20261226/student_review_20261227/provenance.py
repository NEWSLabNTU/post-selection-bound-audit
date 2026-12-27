from pathlib import Path
from hashlib import sha256
logs=Path('cl1329_keyan11/b2_1226/look_v0_08_call01.txt')
lines=logs.read_bytes().decode('utf-8-sig').splitlines()
print("admin-excerpt",logs,'source sha',sha256(logs.read_bytes()).hexdigest(),'lines 68 to 74 only')
for k in [298,253,248,245,259,243,244]:
    p=Path('cl1329_keyan11/ndp_s5_port/nl04/code/tree/cl436_womd_reader_implementation/s12/records/cl885_candidate_and_A/candidate/dev35/cl298/')/('cl%d_core.py'%k)
    h=sha256(p.read_bytes()).hexdigest()
    expected=[r.split()[2] for r in lines[67:74] if r.startswith('MOD '+p.name+' ')]
    print(p.name,h,'reference in program manifest',expected,'same bytes' if [h]==expected else 'local reference only')
print('Different branch identities cannot by themselves establish a deployment discrepancy.')