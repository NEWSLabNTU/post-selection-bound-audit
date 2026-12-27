"""One contact with 139: puts the synthetic walk into one new folder, runs it on the processor at the lowest priority, prints its result.
It opens no real run folder, sends no signal to anything it did not start and deletes nothing. The card is asked once, read only, at the start.
send139.py show|send TAG TAR_SHA LIST_SHA"""
import sys,json,re,datetime,subprocess
from common import sha
from pathlib import Path
W=Path(__file__).resolve().parent;R=W/'contact'
action,tag,tar,listed=sys.argv[1:]
assert re.fullmatch('[a-z0-9]+',tag) and all(re.fullmatch('[0-9a-f]{64}',h) for h in (tar,listed))
raw=(W/('kit139_'+tag+'.tar')).read_bytes();assert sha(raw)==tar
PY='/var/tmp/thsxw_mtr_womd07_139_20261210/runtime/bin/python'
cmd=f"""set -eu
umask 077
nvidia-smi -i 0 --query-gpu=index,uuid,driver_version,memory.free,utilization.gpu --format=csv,noheader,nounits
date -Is
test "$(id -un)" = thsxw
test "$(hostname)" = newslab-server139
d=/home/thsxw/MT_CL1330_08B_WALK_{tag}
cd /home/thsxw
test "$(pwd -P)" = /home/thsxw
test ! -e "$d" && test ! -L "$d"
test "$(df -B1 --output=avail /home/thsxw | tail -n 1)" -gt 60000000000
test "$(awk '/^MemAvailable:/{{print $2}}' /proc/meminfo)" -gt 25000000
test "$(sha256sum {PY}3.10 | cut -c1-64)" = 181f1035a41fb4dcfe6b56fd0fc7bbe3bd80eb361b55a1d54ad44bcb36c508c8
mkdir -m 700 "$d"
cd "$d"
tar -xf -
test "$(sha256sum KIT.sha256 | cut -c1-64)" = {listed}
sha256sum --quiet -c KIT.sha256
echo PLACED
timeout -k 10 400 env -i HOME=/home/thsxw PATH=/usr/bin:/bin LC_ALL=C.UTF-8 PYTHONNOUSERSITE=1 CUDA_VISIBLE_DEVICES= /usr/bin/nice -n 19 /usr/bin/ionice -c 3 {PY} -B "$d/exec/cl1330_mt/tail08/walk139/on139.py" "$d" </dev/null || echo WALK_RC $?
cat RESULT
du -s -B1M . | cut -f1
date -Is
"""
print(cmd)
if action=='send':
    R.mkdir(exist_ok=True)
    def save(ext,b):
        with (R/(tag+'.'+ext)).open('xb') as f:f.write(b)
        print(ext,sha(b))
    now=lambda:datetime.datetime.now().astimezone().isoformat()
    save('cmd',cmd.encode());save('input.sha256',tar.encode());began=now()
    p=subprocess.run(['ssh','-o','BatchMode=yes','-o','StrictHostKeyChecking=yes','-o','ConnectTimeout=18','-o','UpdateHostKeys=no','-o','ServerAliveInterval=15','thsxw@10.4.42.139',cmd],input=raw,capture_output=True,timeout=500)
    save('out',p.stdout);save('err',p.stderr);save('status',json.dumps([began,now(),p.returncode]).encode())
    print('rc',p.returncode);print(p.stdout.decode('utf-8','replace'));print(p.stderr.decode('utf-8','replace')[-1500:])
