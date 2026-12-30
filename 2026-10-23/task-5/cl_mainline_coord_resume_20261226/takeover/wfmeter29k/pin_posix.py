"""Independent POSIX identity only. No site call."""
from pathlib import Path,PurePosixPath
import json,hashlib
B=Path(__file__).resolve().parent
cmd='/home/thsxw/P12_WF_29K01/t5/cl1328_wf_origin/p12_29h/fit_h/29i/29k/worker_wf_k.py'
digest='74247c4156e925360edb918fb63d37317b9647e2861e0a02447ad8def6a44577'
runtime='e7c04c383dfe1503ca6dfeb24529d1290af8b709107ea5b17d00416343579a3e'
stage='91d6144546573582bc5edbd9e3b80b4b0f60d1f78f42206e7792e98e4b384299'
pin=hashlib.sha256(json.dumps([cmd,digest,runtime,'WF29K01',stage],separators=(',',':')).encode('ascii')).hexdigest()
for name in ('start.sh','status.sh'):
 code=(B/name).read_text(encoding='ascii').split("<<'WF_ADMIN'\n")[1].rsplit('\nexit_code(',1)[0]
 g={}
 exec(code.replace('from pathlib import Path','from pathlib import PurePosixPath as Path'),g)
 for observed,expected in ((g['CMD'],cmd),(g['PIN'],pin),(g['ADMIN'],PurePosixPath('/home/thsxw/P12_WF_29K01/admin_WF29K01'))):
  print(name,'observed',observed,'expected',expected)
  assert observed==expected
