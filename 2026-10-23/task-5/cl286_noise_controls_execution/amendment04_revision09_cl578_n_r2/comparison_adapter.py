"""Comparison job body only; unchanged r1 worker owns detachment and markers."""
from pathlib import Path
import json,os,subprocess,sys
ROOT=Path(os.environ['CL286_P14_BUNDLE'])
def main():
    target=ROOT/'cases/N/p14_compare.py'
    p=subprocess.run([sys.executable,'-B',str(target)])
    if p.returncode:return p.returncode
    result=json.loads((ROOT/'cases/N/P14_COMPARISON.json').read_bytes())
    if result.get('passed') is not True:raise RuntimeError('comparison did not pass')
    print('P14_PREPARED '+json.dumps(result),flush=True);return 0
if __name__=='__main__':raise SystemExit(main())
