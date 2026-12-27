from c20 import *
import zipfile,ast
summary=P/(sys.argv[1]+'.md')
receipt=P/('CLAIMS_'+summary.stem+'.txt')
record=P/'RECORD_CL1320.md'
nextuse=P/'NEXT_USE_CL1320_r2.md'
public=[summary,receipt,record,nextuse,P/'OWNER_SECTION2.txt',P/'CLAIMS_RECORD_CL1320.txt',P/'CLAIMS_NEXT_USE_CL1320_r2.txt',P/'WF20_CANDIDATE.json',*sorted(work.iterdir())]
items={x:('package',h(x)) for x in public}
for doc in [summary,record,nextuse,F]:
 fullcheck(doc)
 for key,(x,d) in claims(doc).items():
    assert h(x)==d
    items.setdefault(x,('local_'+doc.stem+'_'+key,d))
for x in [T/'cl1293_wf241_exit_archive/REQUEST_CL1293.txt',B/'bind20.py',B/'build20b.py',B/'wf20.txt',B/'d20.txt',src/'9672_10.4.42.241/stdout.txt',src/'9671_10.4.42.241/meta.json',src/'9673_10.4.42.241/meta.json',mt/'cl1311_mtr139_r2/collect07c1312010.status',dd/'cl1317_dense/c05_17.sh',T/'cl1318_wf_main/PREPARED.json']:
 items.setdefault(x,('local_evidence',h(x)))
for name in ['SUMMARY_CL1320.md','NEXT_USE_CL1320.md','work/SUMMARY_CL1320.log','work/NEXT_USE_CL1320.log','work/timing20.py','work/calcs.txt','work/build20.py']:
 x=P/name
 items[x]=('rejected_preserved_only',h(x))
for n,index,root in [(28,dt18/'AB.sha256',dt18/'AB'),(25,p19/'K6_r3.sha256',T),(9,work/'SUPPLEMENT.sha256',work)]:
 rows=t(index).splitlines()
 assert len(rows)==n
 items.setdefault(index,('local_manifest',h(index)))
 for row in rows:
    d,f=row.split('  ')
    assert h(root/f)==d
    items.setdefault(root/f,('local_'+index.stem+'_base',d))
for x in [dd/'cl1319_dense/C/bridge/parent19.py',dd/'cl1319_dense/C/relay19.py']:
 assert h(x)+'  '+x.relative_to(dd/'cl1319_dense/C').as_posix() in t(dd/'cl1319_dense/C.sha256').splitlines()
 items.setdefault(x,('local_private_route_source',h(x)))
a=j(P/'WF20_CANDIDATE.json')
assert len(a['code'])==80 and not a['authority'] and not a['release']
assert hashlib.sha256((json.dumps(a['code'],sort_keys=True,separators=(',',':'))+'\n').encode()).hexdigest()==a['plan_code']
l=t(work/'WF_LAYOUT.tsv').splitlines()
assert len(l)==84
for row in l:
 d,k,x=row.split('\t')
 assert h(T/x)==d
 if k.startswith('wf16/'):assert a['code'][k]==d
 items.setdefault(T/x,('local_layout',d))
for f in work.glob('*.py'):ast.parse(t(f))
for x in public:
 assert not any(v in t(x) for v in ('BEGIN PRIVATE KEY','BEGIN OPENSSH','PRIVATE KEY-----','https://oauth'))
index=P/'INDEX_CL1320.tsv'
with index.open('x',encoding='utf-8',newline='\n') as f:
 f.write('status\trelative_to_T5\tbytes\tsha256\n')
 for x,(status,d) in items.items():
    f.write(f'{status}\t{x.relative_to(T)}\t{x.stat().st_size}\t{d}\n')
public.append(index)
out=P/'CL1320_20261217.zip'
with zipfile.ZipFile(out,'x',compression=zipfile.ZIP_DEFLATED) as z:
 for item in public:z.write(item,item.relative_to(P).as_posix())
with zipfile.ZipFile(out) as z:
 assert len(z.namelist())==len(public) and z.testzip() is None
 for f in public:assert z.read(f.relative_to(P).as_posix())==f.read_bytes()
print('local PASS',len(public),len(items))
print(json.dumps([[f.name,f.stat().st_size,h(f),m] for f,m in zip([summary,receipt,index,out],['text/markdown','text/plain','text/tab-separated-values','application/zip'])]))
