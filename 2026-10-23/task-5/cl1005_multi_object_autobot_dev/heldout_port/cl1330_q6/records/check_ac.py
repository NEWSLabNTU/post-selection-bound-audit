"""PC source only. Do not load or run the entry, use invented arrays only."""
from pathlib import Path
import hashlib,difflib,ast,sys
root=Path(__file__).resolve().parent.parent
orig=root.parents[2]/'cl1330_hp_origin'
sys.path.insert(0,str(root))
def sha(x):return hashlib.sha256(x).hexdigest()
def sources(name,digest):
    b=(orig/(name+'.tsv')).read_bytes()
    assert sha(b)==digest
    rows=[line.split('\t') for line in b.decode().splitlines()]
    assert len(rows)==len({n for h,n in rows})
    assert ({n for h,n in rows}|({"make_config.py"} if name=="q6" else set()))=={p.name for p in (orig/name).iterdir() if p.is_file()}
    out={}
    for h,n in rows:
        assert n==Path(n).name and n.endswith(('.py','.sh','ho_tables.json'))
        v=(orig/name/n).read_bytes()
        assert sha(v)==h
        out[n]=v.decode()
        if n.endswith('.py'):ast.parse(v)
    print(name,len(rows),digest)
    return out
prev=sources('q6','7e6a3df28f0b428284650aea521d460863010e25ea64e55bdf44b7f13c2112ed')
ac=sources('ac','ae2f10d9b74aa66af8e322d965025b63d8e8b0ebd5daef52f9d8033fbdf186d5')
assert prev.keys()<=ac.keys() and ac.keys()-prev.keys()=={'supply.py','site_bootstrap.py'}
assert {n for n in prev if ac[n]!=prev[n]}=={'ho_label.py','ho_common.py','site_entry.py','config30.py'}
assert ac['supply.py'].encode()==(root/'supply.py').read_bytes()
patch=''.join(''.join(difflib.unified_diff(prev.get(k,'').splitlines(True),v.splitlines(True),fromfile='a/'+k,tofile='b/'+k)) for k,v in sorted(ac.items())).encode()
assert patch==(orig/'ac.diff').read_bytes()
print('recomputed AC diff',sha(patch))
def io(s):
    return sorted(ast.unparse(n) for n in ast.walk(ast.parse(s)) if isinstance(n,ast.Call)
        and ast.unparse(n.func).split('.')[-1] in {'open','load','sha_file','read_package','read_bytes','read_text'})
for n in ('ho_label.py','ho_common.py'):
    assert io(ac[n])==io(prev[n])
assert not io(ac['supply.py'])
assert "'supply.py'" in ac['ho_common.py'] and "proof['table']" in ac['ho_common.py']
s=ac['ho_label.py']
order=["proof['man']", 'supply.schema(', 'supply.seals(', 'supply.support(', 'reader = registered_reader(', 'reader.read(pop.keys)', 'supply.verify24(', 'extra30.gate(', "R.at('main_scores')", 'R.main_sealed = True', "R.event('check_donor_ratio'",'extra30.optional(']
idx=[s.index(t) for t in order]
assert sorted(idx)==idx
print('unchanged supply-side I/O, ordering lines',*[s.count('\n',0,i)+1 for i in idx])
assert "self.disclosure in ('A', 'C')" in ac['site_entry.py'] and "branch in ('A','C')" in ac['config30.py']
test=(root/'check_entry.py').read_text()
assert test.count("('q6','q6_off')")==1
exec(compile(test.replace("('q6','q6_off')","('ac',)"),'check_entry.py','exec'))
for c in q.ARMS:
    for s in q.ROWS:
        for k in q.FIELDS:
            bad=copy.deepcopy(want)
            bad[c][s][k]=np.nextafter(bad[c][s][k],math.inf)
            reject(q.verify24,W,reg,bad,newdiff)
print('AC supply: 24/24 adjacent-float substitutions rejected. No deployment, registration or live evidence.')


