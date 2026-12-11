"""Local integrity verification and safe extraction; no model execution."""
import json,hashlib,zipfile
from pathlib import Path
base=Path(__file__).resolve().parents[1]/'outputs'
for name in ['swap_gap_diagnostic_v1','unitraj_screen_v2']:
 root=base/name;manifest=json.loads((root/'DELIVERY.json').read_text());archive=base/(name+'_results.zip')
 assert archive.stat().st_size==manifest['bytes']
 actual=hashlib.sha256(archive.read_bytes()).hexdigest();assert actual==manifest['SHA256']
 with zipfile.ZipFile(archive) as z:
  assert z.testzip() is None
  for item in z.infolist():
   target=(root/item.filename).resolve();assert target.is_relative_to(root.resolve())
  z.extractall(root)
 reg=json.loads((root/'REGISTRATION.json').read_text())
 for n,h in reg['files_SHA256'].items():assert hashlib.sha256((root/n).read_bytes()).hexdigest()==h
 assert json.loads((root/'DELIVERY_AUDIT.json').read_text())['passed']
 receipt=dict(passed=True,SHA256=actual,bytes=manifest['bytes'],CRC_passed=True,source_files_verified=True,local_inference=False)
 (root/'LOCAL_DELIVERY_VERIFICATION.json').write_text(json.dumps(receipt,indent=2));print(name,receipt)
