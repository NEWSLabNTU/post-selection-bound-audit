from c18 import *
import zipfile
summary=P/(sys.argv[1]+'.md')
receipt=P/('CLAIMS_'+summary.stem+'.txt')
fullcheck(summary)
assert h(summary)=='ef8e824d1528e617de9e3107f50a46efb70835004b7397e455402276ac7906a7'
layout=w18/'LAYOUT.tsv'
public=[summary,receipt,P/'WF_CL1318_BINDING.json',P/'dense/link18.py',P/'dense/main_candidate_CL1318.py',P/'dense/change.diff',P/'dense/k6_method18.py',P/'dense/k6_pairs18.py',P/'dense/GROUPS_CL1318.tsv',B/'group_plan.py']
items={x:('package',h(x)) for x in public}
for doc in [summary,P/'REQUEST_DT_CL1318.md']:
    for key,(x,d) in claims(doc).items():
        assert h(x)==d
        items.setdefault(x,('local_'+doc.stem+'_'+key,d))
for row in t(layout).splitlines():
    d,k,x=row.split('\t')
    assert h(T/x)==d
    items.setdefault(T/x,('local_layout',d))
for n,manifest,root in [(28,'AB.sha256',dt18/'AB'),(13,'CDE.sha256',dt18/'CDE')]:
    rows=t(dt18/manifest).splitlines()
    assert len(rows)==n
    for row in rows:
        d,f=row.split('  ')
        assert h(root/f)==d
        items.setdefault(root/f,('local_'+manifest.split('.')[0]+'_base',d))
for f in ['check_pc.py','endpoint.py','bridge/routes_c18.py','bridge/site18_pc.py']:
    file=dt18/'C18'/f
    assert h(file)+'  '+file.relative_to(T).as_posix() in t(dt18/'C18/pins.txt').splitlines()
    items[file]=('local_C18_overlay',h(file))
items[P/'OWNER_CL1318.txt']=('local_effective_ruling',h(P/'OWNER_CL1318.txt'))
items[P/'REQUEST_DT_CL1318.md']=('local_request_amended_by_owner',h(P/'REQUEST_DT_CL1318.md'))
for k in ('routes.py','site18.py'):
    items[dt18/'CDE/bridge'/k]=('local_superseded_for_C',h(dt18/'CDE/bridge'/k))
assert set(public[2:])<=set(p for p,d in claims(summary).values())
index=P/'INDEX_CL1318.tsv'
with index.open('x',encoding='utf-8',newline='\n') as f:
    f.write('status\trelative_to_T5\tbytes\tsha256\n')
    for x,(status,d) in items.items():
        f.write(f'{status}\t{x.relative_to(T)}\t{x.stat().st_size}\t{d}\n')
public.append(index)
out=P/'CL1318_20261217.zip'
with zipfile.ZipFile(out,'x',compression=zipfile.ZIP_DEFLATED) as z:
    for item in public:z.write(item,item.relative_to(P).as_posix())
with zipfile.ZipFile(out) as z:
    assert len(z.namelist())==len(public) and z.testzip() is None
    for f in public:assert z.read(f.relative_to(P).as_posix())==f.read_bytes()
print('local PASS',len(public),len(items))
print(json.dumps([[f.name,f.stat().st_size,h(f),m] for f,m in zip([summary,receipt,index,out],['text/markdown','text/plain','text/tab-separated-values','application/zip'])]))
