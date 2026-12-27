from c22 import *
import zipfile, ast
summary=P/(sys.argv[1]+'.md')
receipt=P/('CLAIMS_'+summary.stem+'.txt')
docs=[summary,P/'REQUEST_CL1322_r3.md',P/'ISSUE_LOCAL_CL1322.md']
public=[p for d in docs for p in [d,P/('CLAIMS_'+d.stem+'.txt')]]+[F,P/'OWNER_BREAK07.txt',P/'OWNER_PARALLEL.txt',P/'OWNER_STORAGE.txt',P/'OWNER_EXECUTE.txt',B/'landing.txt',B/'split22.txt',B/'start22.txt',B/'independent22.txt',B/'rvclose22.txt',P/'plan07.py',P/'batch08.py',P/'b3/lineage22.py',P/'b3/source22.py',P/'b3/anchors22.py']
items={x:('package',h(x)) for x in public}
for d in docs:
 fullcheck(d)
 for key,(x,digest) in claims(d).items():
    assert h(x)==digest
    items.setdefault(x,('local_'+d.stem+'_'+key,digest))
family=P/'b3/r2'
base=set(t(dt18/'AB.sha256').splitlines())
assert sum(row in base for row in t(family/'AB.sha256').splitlines())==23
for row in t(family/'AB.sha256').splitlines():
 if row in base:continue
 v,n=row.split('  ')
 opt=[family/'AB'/n]
 if n.startswith('bridge/'):opt+=[P/'b3'/Path(n).name,P/Path(n).name]
 x=next(x for x in opt if x.is_file() and h(x)==v)
 ast.parse(t(x),feature_version=(3,10))
 items.setdefault(x,('local_AB_candidate',v))
for x in [family/n for n in ('site22.py','AB_inputs22.py','AB.sha256','local.diff')]:
 items.setdefault(x,('local_AB_candidate',h(x)))
for n,v in json.loads(t(a22/'linked22/package/MANIFEST.B1')).items():
 x=a22/'linked22/package'/n
 assert h(x)==v
 items.setdefault(x,('local_118',v))
for x in public:
 assert not any(v in t(x) for v in ('BEGIN PRIVATE KEY','BEGIN OPENSSH','PRIVATE KEY-----','https://oauth'))
index=P/'INDEX_CL1322.tsv'
with index.open('x',encoding='utf-8',newline='\n') as f:
 f.write('status\trelative_to_T5\tbytes\tsha256\n')
 for x,(status,d) in items.items():
    f.write(f'{status}\t{x.relative_to(T)}\t{x.stat().st_size}\t{d}\n')
public.append(index)
out=P/'CL1322_20261218.zip'
with zipfile.ZipFile(out,'x',compression=zipfile.ZIP_DEFLATED) as z:
 for item in public:z.write(item,item.relative_to(P).as_posix())
with zipfile.ZipFile(out) as z:
 assert len(z.namelist())==len(public) and z.testzip() is None
 for f in public:assert z.read(f.relative_to(P).as_posix())==f.read_bytes()
print('local PASS',len(public),len(items))
print(json.dumps([[f.name,f.stat().st_size,h(f),m] for f,m in zip([summary,receipt,index,out],['text/markdown','text/plain','text/tab-separated-values','application/zip'])]))
