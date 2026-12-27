from c19 import *
import zipfile,ast
summary=P/(sys.argv[1]+'.md')
receipt=P/('CLAIMS_'+summary.stem+'.txt')
fullcheck(summary)
D=dd/'cl1319_dense'
L=T/'cl1319_hp_origin'
public=[summary,receipt,P/'K6_r3.sha256',*sorted((P/'k6r3').iterdir())]
items={x:('package',h(x)) for x in public}
for key,(x,d) in claims(summary).items():
    assert h(x)==d
    items.setdefault(x,('local_'+key,d))
for x in (F,R,q(52),q(52).with_name('CLAIMS_'+q(52).stem+'.txt'),B/'check19_r3.py',T/'cl1319_wf_main/seal19.sh',L/'records/assembly.txt',mt/'cl1319_mt/interval19.py'):
    items.setdefault(x,('local_evidence',h(x)))
for row in t(q(26)).splitlines():
    d,k,x=row.split('\t')
    assert h(T/x)==d
    items.setdefault(T/x,('local_layout',d))
for n,index,root in [(28,dt18/'AB.sha256',dt18/'AB'),(25,P/'K6_r3.sha256',T)]:
    rows=t(index).splitlines()
    assert len(rows)==n
    items.setdefault(index,('local_manifest',h(index)))
    for row in rows:
        d,f=row.split('  ')
        assert h(root/f)==d
        items.setdefault(root/f,('local_'+index.stem+'_base',d))
for x in [D/'C/bridge/parent19.py',D/'C/relay19.py']:
    assert h(x)+'  '+x.relative_to(D/'C').as_posix() in t(D/'C.sha256').splitlines()
    items[x]=('local_private_route_source',h(x))
for k,a in j(L/'binding/HOLDER_BINDING.json')['modules'].items():
    x=T/a['path']
    assert h(x)==a['sha256']
    items.setdefault(x,('local_hp_binding',h(x)))
index=P/'INDEX_CL1319.tsv'
with index.open('x',encoding='utf-8',newline='\n') as f:
    f.write('status\trelative_to_T5\tbytes\tsha256\n')
    for x,(status,d) in items.items():
        f.write(f'{status}\t{x.relative_to(T)}\t{x.stat().st_size}\t{d}\n')
public.append(index)
out=P/'CL1319_20261217.zip'
with zipfile.ZipFile(out,'x',compression=zipfile.ZIP_DEFLATED) as z:
    for item in public:z.write(item,item.relative_to(P).as_posix())
with zipfile.ZipFile(out) as z:
    assert len(z.namelist())==len(public) and z.testzip() is None
    for f in public:assert z.read(f.relative_to(P).as_posix())==f.read_bytes()
print('local PASS',len(public),len(items))
print(json.dumps([[f.name,f.stat().st_size,h(f),m] for f,m in zip([summary,receipt,index,out],['text/markdown','text/plain','text/tab-separated-values','application/zip'])]))
