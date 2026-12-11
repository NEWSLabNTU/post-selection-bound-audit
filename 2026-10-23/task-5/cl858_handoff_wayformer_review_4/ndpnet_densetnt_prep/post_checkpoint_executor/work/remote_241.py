"""Foreground 241 transport using CL250 SSH settings; private receipts only."""
import json, subprocess, sys
from pathlib import Path
script, receipt = map(Path, sys.argv[1:])
cmd = ['ssh', '-o', 'BatchMode=yes', '-o', 'StrictHostKeyChecking=yes', '-o', 'ConnectTimeout=15', '-o', 'ServerAliveInterval=15', '-o', 'ServerAliveCountMax=4', 'thsxw@10.4.42.241', 'bash --noprofile --norc -s']
with receipt.open('xb') as out:
    out.write((json.dumps(cmd)+'\n').encode()); out.flush()
    p = subprocess.run(cmd, input=script.read_bytes().replace(b'\r\n',b'\n'), stdout=out, stderr=subprocess.STDOUT)
print('exit',p.returncode,'receipt',receipt)
sys.exit(p.returncode)
