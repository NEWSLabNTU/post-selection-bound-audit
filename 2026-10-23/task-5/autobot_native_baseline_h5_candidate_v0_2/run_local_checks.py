"""Run the local-only basics once; preserve raw stdout/stderr and exit."""
import argparse
import hashlib
import json
from pathlib import Path
import subprocess
import sys
import time
ROOT=Path(__file__).resolve().parent
def main():
    ap=argparse.ArgumentParser();ap.add_argument('--output',required=True);a=ap.parse_args()
    output=Path(a.output).resolve();output.mkdir(exist_ok=False)
    argv=[sys.executable,'-B',str(ROOT/'basic_checks.py'),'--out',str(output/'run')]
    started=time.time_ns()
    p=subprocess.run(argv,stdout=subprocess.PIPE,stderr=subprocess.PIPE,timeout=60)
    (output/'stdout.bin').write_bytes(p.stdout);(output/'stderr.bin').write_bytes(p.stderr)
    receipt={'argv':argv,'started_ns':started,'finished_ns':time.time_ns(),'exit_code':p.returncode,
             'stdout_sha256':hashlib.sha256(p.stdout).hexdigest(),'stdout_bytes':len(p.stdout),
             'stderr_sha256':hashlib.sha256(p.stderr).hexdigest(),'stderr_bytes':len(p.stderr)}
    (output/'EXIT.json').write_text(json.dumps(receipt,ensure_ascii=True,indent=2)+'\n',encoding='ascii')
    print(json.dumps(receipt));return p.returncode
if __name__=='__main__':raise SystemExit(main())
