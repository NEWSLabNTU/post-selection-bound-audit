from c21 import *
import zipfile,ast
summary=P/(sys.argv[1]+'.md')
receipt=P/('CLAIMS_'+summary.stem+'.txt')
cand=P/'candidate'
hp=T/'cl1321_hp_origin/bytes_delta'
public=[summary,receipt,P/'OWNER_HP_CL1321.txt',P/'OWNER_HP_BYTES_CL1321.txt',*sorted(x for x in cand.rglob('*') if x.is_file()),*sorted((P/'t1_revision').iterdir())]
items={x:('package',h(x)) for x in public}
for doc in [summary,F,hp.parent/'CUSTODY_CL1321.md',hp.parent/'approved_delta/ACQUISITION.md']:
 fullcheck(doc)
 for key,(x,d) in claims(doc).items():
    assert h(x)==d
    items.setdefault(x,('local_'+doc.stem+'_'+key,d))
for x in [T/'cl1293_wf241_exit_archive/REQUEST_CL1293.txt',B/'build21.py',B/'t1fix.py',B/'SUMMARY_CL1321_r2.log',mt/'cl1321_mt/interval21.py',dd/'cl1317_dense/c05_17.sh',P/'SUMMARY_CL1321.md',hp/'records/build.txt',hp/'records/resources.txt',hp/'resource_input.py',hp/'build_bytes.py']:
 items.setdefault(x,('local_evidence',h(x)))
hpmap=j(hp/'projection.json')
def actual(k):
 x=hp/'T5'/k
 return x if x.is_file() else T/k
for k,r in hpmap['files'].items():
 x=hp/'guest'/k
 if not x.is_file():x=actual(k)
 assert h(x)==r['review_only'],k
 items.setdefault(x,('local_hp07_selected',h(x)))
for k,r in hpmap['modules'].items():
 x=actual(r['path'])
 assert h(x)==r['sha256']
 items.setdefault(x,('local_hp07_module',h(x)))
for line in t(actual('cl1312_keyan10/hp/pins.tsv')).splitlines():
 d,k=line.split('\t')
 x=actual(k)
 assert h(x)==d,k
 items.setdefault(x,('local_hp07_link',h(x)))
with zipfile.ZipFile(actual('cl1312_hp_origin/code_only.zip')) as z:
 p=j(actual('cl1312_hp_origin/files.json'))
 assert len(p)==51 and len(z.namelist())==52 and set(z.namelist())==set(p)|{'files.json'} and z.testzip() is None
 assert z.read('files.json')==actual('cl1312_hp_origin/files.json').read_bytes()
 for n,d in p.items():assert hashlib.sha256(z.read(n)).hexdigest()==d
for n,index,root in [(28,dt18/'AB.sha256',dt18/'AB'),(25,p19/'K6_r3.sha256',T),(19,cand/'MANIFEST.sha256',cand)]:
 rows=t(index).splitlines()
 assert len(rows)==n
 items.setdefault(index,('local_manifest',h(index)))
 for row in rows:
    d,f=row.split('  ')
    assert h(root/f)==d
    items.setdefault(root/f,('local_'+index.stem+'_base',d))

ts=t(P/'t1_revision/SOURCES.tsv').splitlines()
assert len(ts)==19
for line,row in zip(ts,t(P/'t1_revision/C_T1.sha256').splitlines()):
 d,k,x=line.split('\t')
 assert h(T/x)==d and row==d+'  '+k
 items.setdefault(T/x,('local_T1',d))
a=j(cand/'wf/WF21.json')
assert len(a['code'])==81 and not a['authority'] and not a['release']
assert hashlib.sha256((json.dumps(a['code'],sort_keys=True,separators=(',',':'))+'\n').encode()).hexdigest()==a['plan_code']
l=t(cand/'wf/LAYOUT21.tsv').splitlines()
assert len(l)==85
for row in l:
 d,k,x=row.split('\t')
 assert h(T/x)==d
 if k.startswith('wf16/'):assert a['code'][k]==d
 items.setdefault(T/x,('local_layout',d))
for f in cand.rglob('*.py'):ast.parse(t(f))
for x in public:
 assert not any(v in t(x) for v in ('BEGIN PRIVATE KEY','BEGIN OPENSSH','PRIVATE KEY-----','https://oauth'))
index=P/'INDEX_CL1321.tsv'
with index.open('x',encoding='utf-8',newline='\n') as f:
 f.write('status\trelative_to_T5\tbytes\tsha256\n')
 for x,(status,d) in items.items():
    f.write(f'{status}\t{x.relative_to(T)}\t{x.stat().st_size}\t{d}\n')
public.append(index)
out=P/'CL1321_20261217.zip'
with zipfile.ZipFile(out,'x',compression=zipfile.ZIP_DEFLATED) as z:
 for item in public:z.write(item,item.relative_to(P).as_posix())
with zipfile.ZipFile(out) as z:
 assert len(z.namelist())==len(public) and z.testzip() is None
 for f in public:assert z.read(f.relative_to(P).as_posix())==f.read_bytes()
print('local PASS',len(public),len(items))
print(json.dumps([[f.name,f.stat().st_size,h(f),m] for f,m in zip([summary,receipt,index,out],['text/markdown','text/plain','text/tab-separated-values','application/zip'])]))
