from closed12 import *
import zipfile
summary=D/(sys.argv[1]+'.md')
receipt=D/('CLAIMS_'+summary.stem+'.txt')
readiness=D/'READINESS_CL1312_r3.md'
rclaim=D/'CLAIMS_READINESS_CL1312_r3.txt'
for q in [summary,readiness,D/'DECISION_CL1312.md']:
    fullcheck(q)
public=[summary,receipt,readiness,rclaim,D/'LATEST_CL1312.txt']
for item in ('wf/inputs.py wf/paper_r2.py wf/positive_r2.py wf/artificial_r2.py wf/crosscheck.py wf/check_mask.py wf/MASK.txt wf/auxiliary.py wf/check_auxiliary.py wf/AUX.txt mt/compare.py dense/next.py q6/ORDER.diff q6/OFFLINE.txt').split():
    public.append(D/item)
index=D/'INDEX_CL1312.tsv'
seen=set(public)
with index.open('x',encoding='utf-8',newline='\n') as f:
    f.write('status\trelative_to_T5\tbytes\tsha256\n')
    for item in public:
        f.write(f'package\t{item.relative_to(T)}\t{item.stat().st_size}\t{h(item)}\n')
    for doc in (summary,readiness):
        for k,(item,d) in claims(doc).items():
            if item not in seen:
                f.write(f'local_ref_{doc.stem}_{k}\t{item.relative_to(T)}\t{item.stat().st_size}\t{d}\n')
                seen.add(item)
public.append(index)
out=D/'CL1312_20261216.zip'
with zipfile.ZipFile(out,'x',compression=zipfile.ZIP_DEFLATED) as z:
    for item in public:z.write(item,item.relative_to(D).as_posix())
with zipfile.ZipFile(out) as z:
    assert len(z.namelist())==len(public) and z.testzip() is None
    for f in public:assert z.read(f.relative_to(D).as_posix())==f.read_bytes()
print('local PASS',len(public),len(seen))
print(json.dumps([[f.name,f.stat().st_size,h(f),m] for f,m in zip([summary,receipt,index,out],['text/markdown','text/plain','text/tab-separated-values','application/zip'])]))
