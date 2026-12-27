nvidia-smi --query-gpu=index,memory.used,utilization.gpu --format=csv,noheader
date -Is; hostname; id -un; uptime; free -m | sed -n 2p
df -B1G --output=source,fstype,size,avail,target /var/tmp /home/thsxw /mnt/wd/thsxw
mount | grep -E 'fuse|nfs|cifs' | cut -c1-200
for d in /var/tmp/MT139-CL1311-07-a01/formal /home/thsxw/MT139-CL1311-07-a01/cold/certificate /home/thsxw/MT_CL1330_ORDER_HIGH_S07_07/formal /home/thsxw/MT_CL1330_ORDER_CERT_07/certificate /mnt/wd/thsxw/MT139-CL1311-08-a01/hot/formal /mnt/wd/thsxw/MT139-CL1311-08-a01/cold/certificate /home/thsxw/MT_CL1330_ORDER_HIGH_S08_08/formal /home/thsxw/MT_CL1330_ORDER_CERT_08/certificate; do
echo "== $d -> $(readlink -f $d)"
timeout 8 ls -la --time-style=+%F $d | cut -c1-110 | head -24
[ -d $d/w ] && echo "w: $(timeout 8 ls $d/w | wc -l) files, $(timeout 8 du -sB1M $d/w | cut -f1) MiB"
done
ps -u thsxw -o pid=,etimes=,args= | cut -c1-110 | grep -v -E 'ps -u|sshd|bash --noprofile|cut -c|grep' | head
command -v rsync ionice nice tmux python3 tar zstd
timeout 9 ssh -n -o BatchMode=yes -o ConnectTimeout=6 -o StrictHostKeyChecking=yes -o UpdateHostKeys=no thsxw@10.4.42.241 hostname 2>&1; echo "to 241 rc $?"
ls -la /home/thsxw/labdrive_home 2>&1 | head -3
date -Is
/usr/bin/python3 -IB - 07 <<'PINS'
"""Read-only: the check digests of F and C out of the acceptance receipt of 06 (241) or 07B (139). The receipt must have the digest known here,
the list of digests must have the one the receipt gives. No ledger is opened. Usage: pins.py 06|07"""
import hashlib, json, os, sys
from pathlib import Path
H = Path('/home/thsxw')
SRC = {'06': (H / 'cl1286_mtr06_gpu0.CL1330/CAUSE', 'c2619323bacfac3f697c637ffc86673c16ad6bc3177e6cc6605f3a3447568908', '/home/thsxw/cl1284_mtr06_gpu0/formal', '/home/thsxw/cl1286_mtr06_gpu0/certificate'),
       '07': (H / 'MT139-CL1311-07-a01.CL1330_07B/SUPPLEMENT', '654a5d13c017fb32d12a0d526986242200c3f680ff3a9c4a6f9adc31db67cc46', '/var/tmp/MT139-CL1311-07-a01/formal', '/home/thsxw/MT139-CL1311-07-a01/cold/certificate')}
p, pin, F, C = SRC[sys.argv[1]]
b = p.read_bytes()
print('receipt', p, 'observed', hashlib.sha256(b).hexdigest(), 'expected', pin)
assert hashlib.sha256(b).hexdigest() == pin
z = json.loads(b)
f = (p.parent / 'fingerprints').read_bytes()
print('fingerprints observed', hashlib.sha256(f).hexdigest(), 'expected', z['fingerprints'])
assert hashlib.sha256(f).hexdigest() == z['fingerprints']
fp = json.loads(f)
print('names in the list', len(fp))
for arm, root in (('F', F), ('C', C)):
    print('PINS', sys.argv[1], arm, json.dumps({k[len(root) + 1:]: v for k, v in sorted(fp.items()) if k.startswith(root + '/') and '/' not in k[len(root) + 1:]}, sort_keys=True))
    print('shards named', sys.argv[1], arm, sum(k.startswith(root + '/w/') for k in fp))
PINS
date -Is
