from c15 import *
import zipfile
import re
summary=P/(sys.argv[1]+'.md')
receipt=P/('CLAIMS_'+summary.stem+'.txt')
docs=[summary,P/'REQUEST_WF_CL1315_r2.md']
public=[summary,receipt,docs[1],P/'CLAIMS_REQUEST_WF_CL1315_r2.txt',P/'wf2/READS.tsv']
for doc in docs:fullcheck(doc)
for line in t(P/'wf2/READS.tsv').splitlines():
    d,name=line.split('\t')
    x=T/name
    assert h(x)==d
    if x.is_relative_to(P) and x.suffix=='.py':public.append(x)
seen=set(public)
index=P/'INDEX_CL1315_r2.tsv'
with index.open('x',encoding='utf-8',newline='\n') as f:
    f.write('status\trelative_to_T5\tbytes\tsha256\n')
    for item in public:
        f.write(f'package\t{item.relative_to(T)}\t{item.stat().st_size}\t{h(item)}\n')
    for doc in docs:
        for key,(x,d) in claims(doc).items():
            if x not in seen:
                f.write(f'local_{doc.stem}_{key}\t{x.relative_to(T)}\t{x.stat().st_size}\t{d}\n')
                seen.add(x)
    for listfile in [P/'wf2/READS.tsv']:
        for row in t(listfile).splitlines():
            d,x=row.split('\t');p0=T/x
            assert h(p0)==d
            if p0 not in seen:
                f.write(f'local_{listfile.stem}\t{x}\t{p0.stat().st_size}\t{d}\n')
                seen.add(p0)
public.append(index)
out=P/'CL1315_20261217_r2.zip'
with zipfile.ZipFile(out,'x',compression=zipfile.ZIP_DEFLATED) as z:
    for item in public:z.write(item,item.relative_to(P).as_posix())
with zipfile.ZipFile(out) as z:
    assert len(z.namelist())==len(public) and z.testzip() is None
    for f in public:assert z.read(f.relative_to(P).as_posix())==f.read_bytes()
print('local PASS',len(public),len(seen))
print(json.dumps([[f.name,f.stat().st_size,h(f),m] for f,m in zip([summary,receipt,index,out],['text/markdown','text/plain','text/tab-separated-values','application/zip'])]))
