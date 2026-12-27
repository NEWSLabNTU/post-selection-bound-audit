from pathlib import Path
import csv, hashlib, io
T=Path(__file__).resolve().parents[2]
def take(p,digest):
    raw=p.read_bytes()
    assert not p.is_symlink() and p.stat().st_nlink==1
    assert hashlib.sha256(raw).hexdigest()==digest, p.name
    return raw
stem='FIRST_READ_ADDITIONS_AND_RHO_20261222_r2'
O=T/'cl_mainline_operations_20261222'
sci='59b93e506323c25461e66c12fcfe49bd5db3d59f3cff091d51047d123625d6d5'
src=take(O/(stem+'.md'),sci).decode()
bindings={t[0]:(T/t[2][3:],t[3]) for t in (l.split(' | ') for l in src.splitlines()) if len(t)==4 and t[0] in ['C'+str(j) for j in range(14,31)]}
for r in ('C14','C16','C17','C18','C19','C20','C21','C23','C24','C25','C26','C27','C28','C29','C30'):take(*bindings[r])

fac=T/'cl829_mtr_formal_training_entry/exec/cl1330_nuplan_pc_20261222/holdout_supp_pc01/FIRST_READ_MTR_NUPLAN_TWO_ITEMS_PC.md'
take(fac,'876e13fab53435c98aa62cbd58d877b3471c02d698b12c50e1cfac45030e7b46')
table=T/'cl1330_keyan10/records/FIRST_READ_TWO_20261222.tsv'
pin='4513adf860d8ef14a21f2ee57142ba146f2512ec2af8809c74e478374295395c'
rows=list(csv.reader(io.StringIO(take(table,pin).decode('utf-8')),delimiter='\t',strict=True))
assert len(rows)==9 and all(len(z)==13 and all(z) for z in rows)
expected={(m,d,f,op) for m,d,f in [('NDPNet','WOMD','F0-29'),('MTR','WOMD','正式臂F'),('MTR','nuPlan','开发'),('MTR','nuPlan','留出')] for op in ['双向照搬损失分账','开门强制替换供体']}
assert {tuple(z[:4]) for z in rows[1:]}==expected
used=set()
for z in rows[1:]:
    assert z[4]=='首读前必核' and z[-1].startswith('仅PC设计')
    assert ('场景' if z[1]=='WOMD' else '车日') in z[9]
    for k in z[11].split(','):
        assert k in bindings
        used.add(k)
assert len(used)==15
print(stem,sci)
print(table.name,pin)
print('CHECKLIST_ONLY 4 domains x 2 items, 15 bound originals, one companion verified; no input, no execution permit')
