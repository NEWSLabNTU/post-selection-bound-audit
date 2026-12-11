"""Deliver all acquired arrays/audits/code, omit large raw development DB/static maps."""
import zipfile,os
from common import *

def main():
 assert read(ROOT/'results/final_audit.json')['passed'];files={};out=ROOT.parent/'wf_risk_cd_gpu_v3.zip';tmp=out.with_suffix('.partial')
 with zipfile.ZipFile(tmp,'w',compression=zipfile.ZIP_DEFLATED,compresslevel=3,allowZip64=True) as z:
  for p in sorted(ROOT.rglob('*')):
   if not p.is_file():continue
   rel=p.relative_to(ROOT)
   if rel.parts[0] in ['inputs','__pycache__'] or p.name=='known_hosts' or p.suffix in ['.partial','.download']:continue
   files[rel.as_posix()]=sha(p);z.write(p,rel.as_posix())
  z.writestr('DELIVERY_MANIFEST.json',__import__('json').dumps(files,indent=2))
 tmp.replace(out);write(ROOT/'DELIVERY.json',dict(passed=True,archive=str(out),bytes=out.stat().st_size,sha256=sha(out),files=len(files),raw_DB_and_maps_omitted=True,source_and_staging_fingerprints_included=True,confirmation_used=False));print('DELIVERY_READY',out.stat().st_size,sha(out),flush=True)
if __name__=='__main__':main()
