from pathlib import Path
import json,hashlib
base=Path(__file__).resolve().parent
p=base.parents[1]/'cl829_mtr_formal_training_entry/exec/eval_4090_118_20261212/records/score_gates_lookc_after08_w26145203.txt'
with (base/'records/later.txt').open('x',encoding='utf-8') as out:
    def check(k,a,b):
        print(k,'observed',a,'expected',b,file=out,flush=True)
        if a!=b:raise ValueError(k)
    buf=p.read_bytes()
    check(p.name,hashlib.sha256(buf).hexdigest(),'ad7cf4b38dadf62b2d74b8c397894a5d6492022a3b614ae5a6a6b64922a34801')
    t=buf.decode('utf-8-sig').splitlines()
    full=json.loads(next(l[5:] for l in t if l.startswith('FULL ')))
    for k,s,h in [('a','formal','a477d4be81d4795f40a9545426a737cc1e4dba45ce239d11274f7f9493c31962'),('b','certificate','f28e461a1691dd37f4b0fc79b47d5da4bb9cdec95b527864e19e5bf2b59c3a45')]:
        check(k+' '+s,full[k]['ledger'],h)
    check('actions',full['actions'],2563170)
    for key,n in full.items():
        if type(n) in (int,float,bool):print(key,n,file=out)
    for i in [7,12,13,15,16,17,36,71,72,73,74,75,82,83]:print(i,t[i-1],file=out)
    print('diag process at L78','diag_full_s08.py' in t[77],file=out)
