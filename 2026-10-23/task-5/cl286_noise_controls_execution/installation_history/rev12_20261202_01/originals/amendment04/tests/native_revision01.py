"""Capture the inherited native Windows checks without PowerShell encoding transformations."""
from datetime import datetime
import hashlib
import json
import os
from pathlib import Path
import subprocess
import sys
TEST=Path(__file__).resolve().parent;TASK=TEST.parents[1];OUT=TASK/'amendment04_revision01_checks'
dest=TASK/'amendment04_work/revision01_verified'/(sys.argv[1] if len(sys.argv)>1 else 'final1')/'native';dest.mkdir(parents=True,exist_ok=False)
records=[]
for label,script in [('windows_journal','windows_journal.py'),('windows_m5','m5_windows.py')]:
    start=datetime.now().astimezone().isoformat()
    env=dict(os.environ,PYTHONUTF8='1',CL286_TEST_TRACE=str(dest/label/'trace'))
    p=subprocess.run([sys.executable,'-B',str(TEST/script)],capture_output=True,env=env)
    folder=dest/label;folder.mkdir(exist_ok=True)
    (folder/'stdout.txt').write_bytes(p.stdout);(folder/'stderr.txt').write_bytes(p.stderr)
    result=json.loads(p.stdout) if not p.returncode else dict(passed=False,exceptions=[p.stderr.decode('utf-8','replace')])
    (folder/'results.json').write_bytes((json.dumps(result,ensure_ascii=False,indent=2)+'\n').encode())
    records.append(dict(case=label,started=start,ended=datetime.now().astimezone().isoformat(),rc=p.returncode,passed=result['passed'],assertions=len(result.get('checks',[]))))
    (dest/'EXECUTIONS.json').write_bytes((json.dumps(records,indent=2)+'\n').encode())
    print(label,p.returncode,records[-1]['assertions'],flush=True)
    if p.returncode:raise SystemExit(p.returncode)
