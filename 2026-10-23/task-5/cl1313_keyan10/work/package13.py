from c13 import *
from closed12 import fullcheck
import zipfile
summary=X/(sys.argv[1]+'.md')
receipt=X/('CLAIMS_'+summary.stem+'.txt')
docs=[summary,X/'MTR_C_CL1313.md',X/'REQUEST_WF_CL1313.md',X/'RUN_PC_CL1313_r4.md']
for doc in docs:fullcheck(doc)
public=[summary,receipt]
for doc in docs[1:3]:public.extend([doc,X/('CLAIMS_'+doc.stem+'.txt')])
for item in ('TIMING_CL1313.txt wf/ingress_r3.py wf/secondary_r2.py wf/profile_eval.py wf/paired_r3.py wf/check_r2.py wf/ALGEBRA.txt wf/check_pair.py wf/PAIR.txt wf/py39.diff wf/SOURCE.tsv wf/FIRST_READ.tsv DIAGNOSTIC.txt').split():public.append(X/item)
seen=set(public)
index=X/'INDEX_CL1313.tsv'
with index.open('x',encoding='utf-8',newline='\n') as f:
    f.write('status\trelative_to_T5\tbytes\tsha256\n')
    for item in public:
        f.write(f'package\t{item.relative_to(T)}\t{item.stat().st_size}\t{h(item)}\n')
    for doc in docs:
        for key,(x,d) in claims(doc).items():
            if x not in seen:
                f.write(f'local_{doc.stem}_{key}\t{x.relative_to(T)}\t{x.stat().st_size}\t{d}\n')
                seen.add(x)
    for listfile in [X/'wf/SOURCE.tsv',X/'wf/FIRST_READ.tsv']:
        for row in t(listfile).splitlines():
            d,x=row.split('\t');p0=T/x
            assert h(p0)==d
            if p0 not in seen:
                f.write(f'local_{listfile.stem}\t{x}\t{p0.stat().st_size}\t{d}\n')
                seen.add(p0)
public.append(index)
out=X/'CL1313_20261216.zip'
with zipfile.ZipFile(out,'x',compression=zipfile.ZIP_DEFLATED) as z:
    for item in public:z.write(item,item.relative_to(X).as_posix())
with zipfile.ZipFile(out) as z:
    assert len(z.namelist())==len(public) and z.testzip() is None
    for f in public:assert z.read(f.relative_to(X).as_posix())==f.read_bytes()
print('local PASS',len(public),len(seen))
print(json.dumps([[f.name,f.stat().st_size,h(f),m] for f,m in zip([summary,receipt,index,out],['text/markdown','text/plain','text/tab-separated-values','application/zip'])]))
