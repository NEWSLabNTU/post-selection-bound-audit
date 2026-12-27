"""Package only approved report classes and this review's own drafts and tables."""
from validate import *
import zipfile
release=[('mainr2','SUMMARY_CL1301_r2.md')]+pairs
for k,n in release:
    review(k,D/n)
items={}
def put(name,role,public=True):
    p=D/name
    assert p.is_file() and p.resolve().is_relative_to(D) and p.name not in ('REQUEST_CL1301.txt','SUMMARY_CL1301.md')
    assert name not in items
    items[name]=[role,'in archive' if public else 'local only',name,str(p),p.stat().st_size,sha(p)]
for k,n in release:
    put(n,'review only, no operation')
    put(proof(D/n).relative_to(D).as_posix(),'adjacent claim receipt')
for n in ['PENDING_CL1301.tsv','RECORD_CL1301.tsv','SOURCES_CL1301.tsv']:
    put(n,'decision matrix' if n.startswith('PENDING') else 'evidence locator')
for folder,count in [('autobot',6),('site',1),('dense',4),('ndp',1),('wf142',4),('mtr',6)]:
    tabs=sorted((D/folder).glob('*.tsv'))
    assert len(tabs)==count,(folder,len(tabs))
    for p in tabs:put(p.relative_to(D).as_posix(),'supporting table')
put('wf142/CHANGES.diff','offline source diff')
for r in csv.DictReader(lines(D/'wf142/FILES.tsv'),delimiter='\t'):
    put('wf142/r2/'+r['draft'],'independent draft, static only')
put('mtr/AFTER_COMPLETION.py','static-only diagnostic review draft')
for name in 'sources.py autobot/coverage.py autobot/fixed.py site/clauses.py dense/estimate.py mtr/status.py wf142/derive.py work/more.py work/compile_notes.py work/validate.py work/package.py'.split():
    put(name,'local evidence processing source')
for n in 'records/validate.txt records/static.txt records/reader_review_r3.txt records/mtr.txt records/coverage.txt records/clauses.txt records/fixed.txt'.split():
    put(n,'local calculation provenance',False)
idx='INDEX_CL1301.tsv'
rows=[['role','distribution','member','absolute_path','bytes','sha256'],*items.values()]
chosen=[r for r in rows[1:] if r[1]=='in archive']
write_table(idx,rows)
archive=D/'CL1301_KEYAN10_20261215.zip'
with zipfile.ZipFile(archive,'x',compression=zipfile.ZIP_DEFLATED) as z:
    for r in chosen:z.write(r[3],r[2])
    z.write(D/idx,idx)
with zipfile.ZipFile(archive) as z:
    assert z.testzip() is None and len(z.namelist())==len(chosen)+1
    assert z.read(idx)==(D/idx).read_bytes()
    for r in chosen:
        assert hashlib.sha256(z.read(r[2])).hexdigest()==r[-1]
print('all indexed files',len(items),'archive members',len(chosen)+1)
for p in [D/'SUMMARY_CL1301_r2.md',D/'CLAIMS_SUMMARY_CL1301_r2.txt',D/'PENDING_CL1301.tsv',D/idx,archive]:
    print(p.name,sha(p),p.stat().st_size)
