"""Run CL512 local report assembly and return final receipt hashes."""
from pathlib import Path
import hashlib,json,subprocess,sys
C=Path(__file__).resolve().parent
R=C/'records'
rc=subprocess.run([sys.executable,'-B',str(C/'record_run.py'),'final_delivery_v2',str(C/'finalize_report_v2.py')],cwd=str(C)).returncode
if rc:
    raise SystemExit(rc)
paths=[R/'final_delivery_v2.before.json',R/'final_delivery_v2.after.json',R/'FINAL_DELIVERY_MANIFEST.json']
print(json.dumps(dict(delivery_records=[dict(path=str(p),sha256=hashlib.sha256(p.read_bytes()).hexdigest()) for p in paths])))
