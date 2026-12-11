from engine import *
import zipfile
assert read(RESULT/'audit/final_audit.json')['passed']
out=ROOT/'listwise_results_full.zip';checks={}
with zipfile.ZipFile(out,'w',zipfile.ZIP_DEFLATED,compresslevel=6) as z:
    for directory in [RESULT]:
        for q in directory.rglob('*'):
            if q.is_file() and q.suffix!='.partial':
                key=str(q.relative_to(ROOT));checks[key]=sha(q);z.write(q,key)
    for pattern in ['*.py','plan.json','execution.json','download_plan.json','实验结果.md','PROTOCOL.md']:
        for q in ROOT.glob(pattern):checks[q.name]=sha(q);z.write(q,q.name)
    for name in ['SHA256_MANIFEST.json','HYDRATION_AUDIT.json','feature_provenance.json']:
        q=INPUT/name;checks['inputs/'+name]=sha(q);z.write(q,'inputs/'+name)
    z.writestr('SHA256_MANIFEST.json',json.dumps(checks,indent=2))
with zipfile.ZipFile(out) as z:
    for key,h in checks.items():assert hashlib.sha256(z.read(key)).hexdigest()==h
write(ROOT/'DELIVERY_MANIFEST.json',dict(completed=True,archive=out.name,sha256=sha(out),bytes=out.stat().st_size,files=len(checks),GPU_used=read(ROOT/'execution.json')['GPU_used'],training_on_local_PC=False))
print('FULL_RESULT_PACKAGE_VERIFIED',out.stat().st_size,flush=True)
