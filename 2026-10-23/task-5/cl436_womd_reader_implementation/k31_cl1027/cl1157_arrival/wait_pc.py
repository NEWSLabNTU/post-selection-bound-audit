"""Local polling only. Each remote request exits after checking exactly one marker."""
from pathlib import Path
from hashlib import sha256
import sys, time, subprocess, datetime
log=Path('cl131_post_seed2_tools/phase_b/ssh_log.py')
check=Path('cl436_womd_reader_implementation/k31_cl1027/cl1157_arrival/poll_landed.sh')
for attempt in range(1,49):
    time.sleep(300)
    assert sha256(log.read_bytes()).hexdigest()=='a921bbcccfaa8e6647291d72f8651666ff7786c9a075389d73f832d0a3abe3a2'
    assert sha256(check.read_bytes()).hexdigest()=='455e391970ce2cf6869b27f281a06a4a59c9b64af1bfff00203c51f27f939e34'
    r=subprocess.run([sys.executable,'-B','-X','utf8',str(log),'10.4.42.241','--script',str(check),'--timeout','90'],
                     capture_output=True)
    out=r.stdout.decode('utf-8','replace')
    print('PC',datetime.datetime.now().astimezone().isoformat(),attempt,flush=True)
    print(out,r.stderr.decode('utf-8','replace'),flush=True)
    if r.returncode or 'host=10.4.42.241 rc=0' not in out: raise SystemExit(2)
    if 'LANDED_PRESENT' in out: break
    if 'WAITING_FOR_LANDED' not in out: raise SystemExit(3)
else:print('END_POLL_INTERVAL')
