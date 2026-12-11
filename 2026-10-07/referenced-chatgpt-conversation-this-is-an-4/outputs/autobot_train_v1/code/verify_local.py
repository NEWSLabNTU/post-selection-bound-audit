import os,sys,tarfile,hashlib,json,shutil
from pathlib import Path
L=Path(__file__).resolve().parents[1]
def sha(p):
 h=hashlib.sha256()
 with p.open('rb') as f:
  for b in iter(lambda:f.read(8<<20),b''):h.update(b)
 return h.hexdigest()
archive=L/'stage_A_evidence.tgz';assert sha(archive)=='ade300bcd5fe8f0d60aa88ebc5a0c0bfb4b20af76a1a0ca8ea5eeb17267a1e37'
dest=L/'evidence';dest.mkdir()
with tarfile.open(archive) as t:
 for m in t.getmembers():assert m.isfile() and not m.issym() and not m.islnk() and (dest/m.name).resolve().is_relative_to(dest.resolve())
 t.extractall(dest)
rows=json.loads((dest/'SHA256_MANIFEST.json').read_text());assert all(sha(dest/r['path'])==r['sha256'] and (dest/r['path']).stat().st_size==r['bytes'] for r in rows)
assert sha(L/'report.md')==sha(dest/'report.md')
for n in ['PROGRESS.md','HUMAN_DECISIONS.md','STAGE_A_RESULT.json','formal_spec.json','SHA256_MANIFEST.json']:
 shutil.copy2(dest/n,L/n)
receipt=dict(archive_sha256=sha(archive),report_sha256=sha(L/'report.md'),verified_artifact_count=len(rows),phase_A_passed=True,phase_B_authorized=False,formal_training_started=False,register_and_prompt_modified=False)
(L/'LOCAL_RECEIPT.json').write_text(json.dumps(receipt,indent=1));print(json.dumps(receipt))
