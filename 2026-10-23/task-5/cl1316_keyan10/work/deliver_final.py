from c16 import *
import zipfile
summary=P/(sys.argv[1]+'.md')
receipt=P/('CLAIMS_'+summary.stem+'.txt')
fullcheck(summary)
layout=P/'wf/LAYOUT.tsv'
public=[summary,receipt,layout,P/'wf/output.py',P/'wf/reduced.py',P/'wf/launch.py',P/'dense/link16.py']
items={x:('package',h(x)) for x in public}
for key,(x,d) in claims(summary).items():
    assert h(x)==d
    items.setdefault(x,('local_'+key,d))
for row in t(layout).splitlines():
    d,k,x=row.split('\t')
    assert h(T/x)==d
    items.setdefault(T/x,('local_layout',d))
index=P/'INDEX_CL1316.tsv'
with index.open('x',encoding='utf-8',newline='\n') as f:
    f.write('status\trelative_to_T5\tbytes\tsha256\n')
    for x,(status,d) in items.items():
        f.write(f'{status}\t{x.relative_to(T)}\t{x.stat().st_size}\t{d}\n')
public.append(index)
out=P/'CL1316_20261217.zip'
with zipfile.ZipFile(out,'x',compression=zipfile.ZIP_DEFLATED) as z:
    for item in public:z.write(item,item.relative_to(P).as_posix())
with zipfile.ZipFile(out) as z:
    assert len(z.namelist())==len(public) and z.testzip() is None
    for f in public:assert z.read(f.relative_to(P).as_posix())==f.read_bytes()
print('local PASS',len(public),len(items))
print(json.dumps([[f.name,f.stat().st_size,h(f),m] for f,m in zip([summary,receipt,index,out],['text/markdown','text/plain','text/tab-separated-values','application/zip'])]))
