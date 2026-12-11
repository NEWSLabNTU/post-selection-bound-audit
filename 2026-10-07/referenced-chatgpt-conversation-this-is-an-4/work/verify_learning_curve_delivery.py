"""Verify received archive and extract review metadata, without model execution."""
import hashlib,json,zipfile
from pathlib import Path,PurePosixPath
root=Path('outputs/data_size_learning_curve_v1').resolve();archive=root.parent/'data_size_learning_curve_v1_results.zip';delivery=json.loads((root/'DELIVERY.json').read_text(encoding='utf-8'))
assert hashlib.sha256(archive.read_bytes()).hexdigest()==delivery['archive_SHA256']
count=0
with zipfile.ZipFile(archive) as z:
 assert z.testzip() is None
 for info in z.infolist():
  rel=PurePosixPath(info.filename);assert not rel.is_absolute() and '..' not in rel.parts
  if len(rel.parts)<3 or rel.parts[0]!='data_size_learning_curve_v1':continue
  wanted=rel.parts[1] in ['tables','source_history'] or (rel.parts[1] in ['results','evaluation'] and rel.suffix=='.json')
  if not wanted:continue
  target=(root.parent/Path(*rel.parts)).resolve();target.relative_to(root);target.parent.mkdir(parents=True,exist_ok=True);target.write_bytes(z.read(info));count+=1
out=dict(passed=True,archive_SHA256=delivery['archive_SHA256'],archive_CRC_verified=True,review_files_extracted=count,no_local_training=True,no_model_forward=True,sealed_access=False)
(root/'DELIVERY_VERIFICATION.json').write_text(json.dumps(out,indent=2),encoding='utf-8');print(json.dumps(out))
