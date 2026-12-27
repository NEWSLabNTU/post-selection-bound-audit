from c14 import *
verify14()
from closed12 import fullcheck
import zipfile
summary=Y/(sys.argv[1]+'.md')
receipt=Y/('CLAIMS_'+summary.stem+'.txt')
docs=[summary,Y/'REQUEST_WF9_CL1314_r2.md',Y/(sys.argv[2]+'.md')]
for doc in docs:fullcheck(doc)
public=[summary,receipt]
for doc in docs[1:3]:public.extend([doc,Y/('CLAIMS_'+doc.stem+'.txt')])
selected=Path(sys.argv[3])
for item in ['WF9_CHECK.txt',selected/'native_link.py','RECONCILE.txt',selected/'READS.tsv',selected/'TEXT.tsv',selected/'PORTS.tsv']:public.append(Y/item)
for line in t(Y/selected/'READS.tsv').splitlines():
    d,name=line.split('\t')
    x=T/name
    assert h(x)==d
    if x.is_relative_to(Y) and x.suffix=='.py':public.append(x)
seen=set(public)
index=Y/'INDEX_CL1314.tsv'
with index.open('x',encoding='utf-8',newline='\n') as f:
    f.write('status\trelative_to_T5\tbytes\tsha256\n')
    for item in public:
        f.write(f'package\t{item.relative_to(T)}\t{item.stat().st_size}\t{h(item)}\n')
    for doc in docs:
        for key,(x,d) in claims(doc).items():
            if x not in seen:
                f.write(f'local_{doc.stem}_{key}\t{x.relative_to(T)}\t{x.stat().st_size}\t{d}\n')
                seen.add(x)
    for listfile in [Y/selected/'READS.tsv']:
        for row in t(listfile).splitlines():
            d,x=row.split('\t');p0=T/x
            assert h(p0)==d
            if p0 not in seen:
                f.write(f'local_{listfile.stem}\t{x}\t{p0.stat().st_size}\t{d}\n')
                seen.add(p0)
public.append(index)
out=Y/'CL1314_20261217.zip'
with zipfile.ZipFile(out,'x',compression=zipfile.ZIP_DEFLATED) as z:
    for item in public:z.write(item,item.relative_to(Y).as_posix())
with zipfile.ZipFile(out) as z:
    assert len(z.namelist())==len(public) and z.testzip() is None
    for f in public:assert z.read(f.relative_to(Y).as_posix())==f.read_bytes()
print('local PASS',len(public),len(seen))
print(json.dumps([[f.name,f.stat().st_size,h(f),m] for f,m in zip([summary,receipt,index,out],['text/markdown','text/plain','text/tab-separated-values','application/zip'])]))
