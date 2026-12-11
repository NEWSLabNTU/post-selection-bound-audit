"""Wait for verified relay batches before running the score entry and reading its outputs."""
import hashlib
import json
from pathlib import Path
import re
import shutil
import subprocess
import sys
import time

d=Path(__file__).resolve().parents[1]
records=d/'records'
manifest=records/'DEC05_CERT_SHA256.txt'
n=len(manifest.read_bytes().splitlines())
assert n==5835
while True:
    rows=(records/'DEC05_TRANSFER.txt').read_text().splitlines()
    pairs=[tuple(map(int,row.split()[:2])) for row in rows]
    expected=[(start,min(100,n-start)) for start in range(0,n,100)]
    assert pairs==expected[:len(pairs)]
    if pairs==expected:
        break
    time.sleep(20)
assert (records/'DEC05_DIFF_VERIFIED.txt').read_text().split()[2]=='9e9a7b33f8538999d65b2ff96b3243fd1044d52319bda130c87c4eda85e1a423'
local=[(p.name,p.stat().st_size) for p in records.glob('DEC05*') if p.is_file()]
# Only hashes, scripts and receipts were written on the PC. No receiver paths are local.
assert all(size<=1_000_000 for _,size in local)
cleanup=dict(files=local,ledger_payload_files=0,free_bytes=shutil.disk_usage(d).free,
             manifest_sha256=hashlib.sha256(manifest.read_bytes()).hexdigest(),verified_files=n)
(records/'DEC05_LOCAL_CLEANUP.json').write_text(json.dumps(cleanup,indent=2))
wrapper=d.parent/'cl131_post_seed2_tools/phase_b/ssh_log.py'
for step in ('score','audit'):
    script=records/f'DEC05_{step}.sh'
    out=subprocess.check_output([sys.executable,str(wrapper),'10.4.42.241','--script',str(script),'--timeout','172800'])
    assert re.search(rb'\[ssh_log\] #\d+ host=10\.4\.42\.241 rc=0',out),out[-1800:]
    (records/f'DEC05_{step.upper()}_RESULT.txt').write_bytes(out)
    print(step,'complete',flush=True)
