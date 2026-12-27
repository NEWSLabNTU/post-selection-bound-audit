from checkdoc24 import *
import zipfile,ast
name=sys.argv[1]
docs=[P/(name+'.md'),P/'STATUS_CL1324_E9_A02_r2.md',P/'REQUEST_DENSE_CL1324.md',P/'REQUEST_K6_CL1324.md']
public=[x for f in docs for x in [f,P/('CLAIMS_'+f.stem+'.txt')]]+[P/n for n in ('AUTOBOT_MAIN.tsv','AUTOBOT_SWINGS.tsv','paper24.py','OWNER_E9_24.txt','OWNER_ACCEPT24.txt','OWNER_HP24.txt','OWNER_E9_A02.txt')]+[p23/'paper23.py',p23/'paper_routes23.py']
public.extend(P/n for n in ('CL1324_REVIEW.pdf','figure24.py','AutoBot_WOMD_CL1324.png','AutoBot_WOMD_CL1324.pdf'))
items={x:('package',h(x)) for x in public}
for doc in docs:
 fullcheck(doc)
 for k,(p,dig) in claims(doc).items():
  assert h(p)==dig
  items.setdefault(p,('local_'+doc.stem+'_'+k,dig))
for p in public:
 if p.suffix=='.py':ast.parse(t(p))
 assert not any(b in p.read_bytes() for b in [b'PRIVATE KEY-----',b'https://oauth'])
ix=P/'INDEX_CL1324_FULL.tsv'
with ix.open('x',encoding='utf8',newline='\n') as f:
 f.write('status\trelative_to_T5\tbytes\tsha256\n')
 for p,(role,dig) in items.items():f.write(f'{role}\t{p.relative_to(T)}\t{p.stat().st_size}\t{dig}\n')
public.append(ix)
sums=P/'SHA256SUMS_CL1324_FULL.txt'
with sums.open('x',encoding='utf8',newline=chr(10)) as f:
 for x in public:f.write(h(x)+'  '+x.name+chr(10))
public.append(sums)
print('members',len(public),'paths',len(items))

out=P/'CL1324_FULL_20261218.zip'
with zipfile.ZipFile(out,'x',compression=zipfile.ZIP_DEFLATED) as z:
 for f in public:z.write(f,f.name)
with zipfile.ZipFile(out) as z:
 assert len(z.namelist())==len(public) and z.testzip() is None
 for f in public:assert z.read(f.name)==f.read_bytes()
for f in (out,ix,docs[0],public[1],sums):print(f.name,f.stat().st_size,h(f))
