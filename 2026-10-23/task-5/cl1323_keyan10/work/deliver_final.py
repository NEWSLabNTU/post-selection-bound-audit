from c23 import *
import zipfile, ast
summary=P/(sys.argv[1]+'.md')
receipt=P/('CLAIMS_'+summary.stem+'.txt')
docs=[summary,P/'ARM_CL1323_r3.md',P/'ISSUE_CL1323.md']
public=[p for d in docs for p in [d,P/('CLAIMS_'+d.stem+'.txt')]]+[F,P/'OWNER_ARM.txt',P/'AUTOBOT_WOMD.tsv',P/'WF_AB_DRAFT.json',P/'paper23.py',P/'recovery23.py',P/'paper_routes23.py']
deps=[p22/'plan07.py',T/'cl1323_wn/paper_wn.py']
for dep in deps:
 assert (P/dep.name).read_bytes()==dep.read_bytes()
 public.append(P/dep.name)
for x in public:
 if x.suffix=='.py':ast.parse(t(x),feature_version=(3,10))
items={x:('package',h(x)) for x in public}
for d in docs:
 fullcheck(d)
 for key,(x,digest) in claims(d).items():
    assert h(x)==digest
    items.setdefault(x,('local_'+d.stem+'_'+key,digest))

d=dd/'cl1323_dense/b3'
for line in t(d/'AB.sha256').splitlines():
 dig,n=line.split('  ',1)
 assert h(d/'AB'/n)==dig
for n,dig in json.loads(t(d/'REVIEW_INPUTS.json'))['pins'].items():assert h(d/n)==dig
for n,dig in json.loads(t(P/'WF_AB_DRAFT.json'))['references'].items():assert h(T/n)==dig
for x in public:
 assert not any(v in t(x) for v in ('BEGIN PRIVATE KEY','BEGIN OPENSSH','PRIVATE KEY-----','https://oauth'))
index=P/'INDEX_CL1323.tsv'
with index.open('x',encoding='utf-8',newline='\n') as f:
 f.write('status\trelative_to_T5\tbytes\tsha256\n')
 for x,(status,d) in items.items():
    f.write(f'{status}\t{x.relative_to(T)}\t{x.stat().st_size}\t{d}\n')
public.append(index)
out=P/'CL1323_20261218.zip'
with zipfile.ZipFile(out,'x',compression=zipfile.ZIP_DEFLATED) as z:
 for item in public:z.write(item,item.relative_to(P).as_posix())
with zipfile.ZipFile(out) as z:
 assert len(z.namelist())==len(public) and z.testzip() is None
 for f in public:assert z.read(f.relative_to(P).as_posix())==f.read_bytes()
print('local PASS',len(public),len(items))
print(json.dumps([[f.name,f.stat().st_size,h(f),m] for f,m in zip([summary,receipt,index,out],['text/markdown','text/plain','text/tab-separated-values','application/zip'])]))
