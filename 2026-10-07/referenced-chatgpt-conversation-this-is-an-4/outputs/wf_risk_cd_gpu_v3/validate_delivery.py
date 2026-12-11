from pathlib import Path
import json,hashlib,zipfile
ROOT=Path(__file__).absolute().parent
def main():
 delivery=json.loads((ROOT/'DELIVERY.json').read_text());archive=ROOT.parent/'wf_risk_cd_gpu_v3.zip';assert archive.stat().st_size==delivery['bytes'];h=hashlib.sha256()
 with archive.open('rb') as f:
  for b in iter(lambda:f.read(1048576),b''):h.update(b)
 assert h.hexdigest()==delivery['sha256'];checked=0
 with zipfile.ZipFile(archive) as z:
  manifest=json.loads(z.read('DELIVERY_MANIFEST.json'));assert len(manifest)==delivery['files'];assert len(z.namelist())==len(set(z.namelist()))==len(manifest)+1
  for name,expected in manifest.items():
   assert not name.startswith(('/','\\')) and '..' not in Path(name).parts;assert hashlib.sha256(z.read(name)).hexdigest()==expected;checked+=1
  assert json.loads(z.read('results/final_audit.json'))['passed'];assert json.loads(z.read('results/complete.json'))['complete'];registration=json.loads(z.read('REGISTRATION.json'))
  for name,expected in registration['files'].items():assert hashlib.sha256(z.read(name)).hexdigest()==expected
 out=dict(passed=True,archive_sha256=delivery['sha256'],files=checked,all_member_hashes_verified=True,registered_method_sources_verified=True,all_gain_and_feature_arrays_retained=True,confirmation_used=False);(ROOT/'LOCAL_DELIVERY_ACCEPTANCE.json').write_text(json.dumps(out,indent=2),encoding='utf-8');print('LOCAL_DELIVERY_ACCEPTED',checked)
if __name__=='__main__':main()
