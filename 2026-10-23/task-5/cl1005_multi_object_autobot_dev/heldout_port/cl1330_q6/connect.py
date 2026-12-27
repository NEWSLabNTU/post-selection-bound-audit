from pathlib import Path
import difflib,hashlib
D=Path(__file__).resolve().parent
T=D.parents[2]
V=D.parent
out=''
for name,rules in {
'ho_common.py':[("LABEL_FILES = ('supplement30.py'","LABEL_FILES = ('supply.py','supplement30.py'"),("def check_a1(cfg):","def check_a1(cfg, proof=None):"),("    return want['seal_manifest_sha256']","    if proof is not None: proof['table']=table\n    return want['seal_manifest_sha256']"),("def population(cfg, m):","def population(cfg, m, proof=None):"),("a1 = check_a1(cfg)","a1 = check_a1(cfg,proof)")],
'ho_label.py':[("def load_prelabel(cfg, pop):","def load_prelabel(cfg, pop, proof=None):"),("    man = json.loads(raw)","    man = json.loads(raw)\n    if proof is not None: proof['man']=man"),("    pop, sealed = U.population(cfg, m)","    import supply\n    proof={}\n    pop, sealed = U.population(cfg, m, proof)"),("    pre = load_prelabel(cfg, pop)","    pre = load_prelabel(cfg, pop, proof)\n    supply.schema(cfg['registered']['tables'])\n    if a.mode=='real':\n        supply.seals(cfg,proof['table'],proof['man'])\n        supply.support(pop,sealed,pre,supply.ORDER)") ]}.items():
    a=(T/'cl1330_hp_origin/q6'/name).read_text(encoding='utf8')
    assert a==(T/'cl1330_hp_origin/q6_off'/name).read_text(encoding='utf8')
    b=a
    for x,y in rules:
        assert b.count(x)==1,x
        b=b.replace(x,y)
    compile(b,name,'exec')
    out+=''.join(difflib.unified_diff(a.splitlines(True),b.splitlines(True),fromfile='a/'+name,tofile='b/'+name))
(D/'connection.diff').write_bytes(out.encode())
files=[D/n for n in ('supply.py','check.py','check_entry.py','connect.py','connection.diff','checks_r2.txt')]
files += [T/n for n in ('cl1303_keyan10_mainlines/auto/KEYS.tsv','cl1307_keyan10/hp/ledger.py','cl1235_q6_owner_record/RECORD_CL1235_Q6_COUNTS_A_r2.md','cl1330_hp_origin/q6.tsv','cl1330_hp_origin/q6_off.tsv','cl1330_hp_origin/q6/ho_label.py','cl1330_hp_origin/q6/ho_common.py','cl1330_hp_origin/q6/join_labels.py','cl1330_hp_origin/q6/supplement30.py')]
files += [V/'records/H2_BINDINGS.txt']
with (D/'SHA256.tsv').open('w',encoding='utf8',newline='') as f:
    for p in files:print(hashlib.sha256(p.read_bytes()).hexdigest(),p.relative_to(T),sep='\t',file=f)

