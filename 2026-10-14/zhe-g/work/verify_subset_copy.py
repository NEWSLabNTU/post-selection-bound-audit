import json,hashlib,csv,gzip,datetime,sys
from pathlib import Path
sys.dont_write_bytecode=True
base=Path(r'C:\Users\12254\Documents\Codex\2026-10-14\zhe-g\outputs\matching_subset_v1')
r=base/'returned_server'
def sha(p):
    h=hashlib.sha256()
    with p.open('rb') as f:
        for b in iter(lambda:f.read(1<<20),b''):h.update(b)
    return h.hexdigest()
manifest=r/'SHA256SUMS'
checks=[]
for line in manifest.read_text().splitlines():
    expected,rel=line.split(None,1); p=r/rel
    checks.append(dict(file=rel,expected=expected,actual=sha(p),equal=sha(p)==expected))
assert all(c['equal'] for c in checks), 'Server sealed-file SHA256 mismatch'
tablechecks=[]
for line in (r/'tables/tables_sha256.txt').read_text().splitlines():
    expected,rel=line.split(None,1); tablechecks.append(dict(file=rel,equal=sha(r/rel)==expected))
assert all(x['equal'] for x in tablechecks)
freeze=json.loads((r/'PROTOCOL_FREEZE.json').read_text())
assert all(sha(r/f)==h for f,h in freeze['files'].items()),'protocol/code changed after pre-run freeze'
complete=json.loads((r/'COMPLETE.json').read_text())
assert complete['status']=='CPU_COMPLETE_ONLY' and complete['formal_forwards']==0
assert json.loads((r/'snapshots/compare.json').read_text())['result']=='IDENTICAL'
counts={}
for m,k in [('SF',18),('WF',19)]:
    counts[m]={}
    for role in ['main','swap']:
        with gzip.open(r/f'tables/donors_{m}_{role}.csv.gz','rt',encoding='utf8') as f:d=list(csv.DictReader(f))
        with gzip.open(r/f'tables/pairs_{m}_{role}.csv.gz','rt',encoding='utf8') as f:p=list(csv.DictReader(f))
        with gzip.open(r/f'tables/sidecar_{m}_{role}.json.gz','rt',encoding='utf8') as f:s=json.load(f)
        assert len(d)==len(s) and len(p)==k*len(d)
        counts[m][role]=dict(donors=len(d),pairs=len(p),sidecar=len(s))
summary=dict(utc=datetime.datetime.now(datetime.timezone.utc).isoformat(),result='ALL_MATCH',sealed_files_checked=len(checks),table_files_checked=len(tablechecks),protocol_freeze_verified=True,formal_forwards=0,counts=counts,files=checks)
(base/'COPY_VERIFICATION.json').write_text(json.dumps(summary,ensure_ascii=False,indent=2),encoding='utf8')
print(json.dumps({k:v for k,v in summary.items() if k!='files'},ensure_ascii=False))
