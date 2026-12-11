"""DRAFT read-only raw-file identity snapshot; invoked only after approval."""
from pathlib import Path
import json,sys
ROOT=Path(__file__).resolve().parent
sys.path.insert(0,str(ROOT/'amendment04'))
from p14_common import approval,digest,load
def main():
    approval();out={}
    for role in ('A1','A2','A3'):
        r=load(ROOT/'truth_run_01'/(role+'.actual.json'));item=r['raw_gains'];p=Path(item['path'])
        assert item['status']=='written' and digest(p)==item['sha256']
        out[role]=dict(path=str(p),sha256=digest(p),bytes=p.stat().st_size,mtime_ns=p.stat().st_mtime_ns)
    print('P14_RAW_IDENTITY '+json.dumps(out),flush=True)
if __name__=='__main__':main()
