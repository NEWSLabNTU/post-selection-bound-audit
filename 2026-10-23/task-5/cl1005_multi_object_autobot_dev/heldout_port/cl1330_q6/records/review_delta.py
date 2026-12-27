"""Compare PC-only source in memory. Never instantiate a reader or import the entry."""
from pathlib import Path
import re,ast,hashlib
D=Path(__file__).resolve().parent
Q=D.parent
T=Q.parents[2]
H=lambda b:hashlib.sha256(b).hexdigest()
diff=(Q/'connection.diff').read_text(encoding='utf8')
def applied(s,k):
    h=diff.split('+++ b/'+k+'\n')[1].split('--- a/')[0]
    for body in re.split(r'^@@ .*?@@\n',h,flags=re.M)[1:]:
        lines=body.splitlines(True)
        before=''.join(x[1:] for x in lines if x[0]!='+')
        after=''.join(x[1:] for x in lines if x[0]!='-')
        assert s.count(before)==1
        s=s.replace(before,after)
    return s
def scan(folder,apply):
    get=lambda f:(folder/f).read_text(encoding='utf8')
    def source(f):
        s=get(f)
        if apply:
            b=applied(s,f)
            ops=lambda x:[ast.unparse(n) for n in ast.walk(ast.parse(x)) if isinstance(n,ast.Call) and ast.unparse(n.func) in ('open','np.load','sha_file','U.sha_file','m.JL.read_package')]
            assert ops(b)==ops(s)
            s=b
        compile(s,f,'exec')
        print(folder.name,f,'virtual' if apply else 'on disk',H(s.encode()))
        return s
    common=source('ho_common.py')
    reader=source('ho_label.py')
    assert "'supply.py'" in common
    assert "proof['table']" in common and "proof['man']" in reader
    order=['supply.schema(', 'supply.seals(', 'supply.support(', 'reader = registered_reader(', 'reader.read(pop.keys)', 'extra30.gate(', "R.at('main_scores')", "R.main_sealed = True", "R.event('check_donor_ratio'",'extra30.optional(']
    idx=[reader.index(t) for t in order]
    assert sorted(idx)==idx
    print('ordered supply, registration, read, gate, main, seal, donor, optional gates PASS')
for name in ('q6','q6_off'):
    folder=T/'cl1330_hp_origin'/name
    missing=not (folder/'supply.py').exists()
    if not missing:assert (folder/'supply.py').read_bytes()==(Q/'supply.py').read_bytes()
    scan(folder,missing)

