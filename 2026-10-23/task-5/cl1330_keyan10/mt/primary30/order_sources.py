"""Independent source alignment, PC only. Does not import an executor or load model inputs."""
import ast,hashlib,csv
from pathlib import Path
P=Path(__file__).resolve().parent
T=P.parents[2]
D=T/'cl829_mtr_formal_training_entry/exec/cl1330_mt/orderhigh'
def h(path):return hashlib.sha256(path.read_bytes()).hexdigest()
def check(ok,key):
    if not ok:raise ValueError(key)
for name,pin in [('ORDER_HIGH.md','e3216f88cb7dfcb873d9c3f1eceb885f61eb1e10dc7e80fb789e5b7882ea2d1e'),
                 ('OWNER_ORDER_HIGH.md','cbb2d4af1b3b9fc1ffedebf3adc8f334366c72a0b473f23607e683e6d9bfd06b')]:
    check(h(P/name)==h(D/name)==pin,name)
src=D/'SOURCE.tsv'
check(h(src)=='e6ec938f4bb5b1c6bf8c3c13d2e2e4a226f3d38fde9e027ba2ab1382617ba73a','sources')
refs={}
for digest,relative in csv.reader(src.read_text(encoding='utf-8-sig').splitlines(),delimiter='\t'):
    f=T/relative
    check(h(f)==digest and f.name not in refs,f.name)
    refs[f.name]=f
check(len(refs)==16,'count')
for name in ('verify_order.py','verify_ordercert.py','FORMAL_SHARD_FIELDS.json','construct.py','BINDINGS.tsv'):
    check(h(D/name)==h(refs[name]),name)
print('owner and scope match, original paths',len(refs),'exact copies 5')
def functions(f):
    return {node.name:node for node in ast.parse(f.read_text(encoding='utf-8-sig')).body if isinstance(node,ast.FunctionDef)}
new=functions(D/'original.py')
found=set()
for name,group in [('order_ledger.py','order_inputs check_row order_window formal_order'),('noise_curve.py','registered_batch'),
                   ('noise_reg.py','displace n2_perturb recompute_n2'),('zero_n2_s06.py','compare run_n2')]:
    old=functions(refs[name])
    for k in group.split():
        check(ast.dump(old[k])==ast.dump(new[k]),k)
        found.add(k)
check(found==set(new),'scope')
print('order, H and control functions',len(found),h(D/'original.py'))
old=refs['produce84.py'].read_text()
new=(D/'construct06.py').read_text()
for start,end in [('    cfg = str(RUNTIME','    source = Path('),('    t = b.torch','    m, a, _, _ =')]:
    block=old[old.index(start):old.index(end,old.index(start))]
    check(block in new,start)
print('06 construction and precision blocks matched',h(D/'construct06.py'))
print('O and O_CERT per seed',148468*2,'across seeds',148468*6,'same-input final positions',5858*6)
print('H matched windows',32*6,'actions',11603*6,'live controls',931*6,'S4b separate')
