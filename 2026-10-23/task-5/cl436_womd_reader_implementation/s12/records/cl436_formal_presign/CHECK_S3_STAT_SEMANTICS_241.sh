set -eu
TZ=UTC /mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python -I -B - <<'PY'
from datetime import datetime, timezone
import json
from pathlib import Path
import re
import socket
import subprocess

path = Path('/home/thsxw/cl436_womd_reader/formal_dev35_evo20/control/formal_serial_controller.py')
assert socket.gethostname() == 'newslab-server-241'
assert path.resolve(strict=True) == path

def snapshot(s):
    return [s.st_dev,s.st_ino,s.st_size,s.st_ctime_ns,s.st_mtime_ns]

def nanoseconds(line):
    first, fraction = line.split('.',1)
    m = re.fullmatch(r'([0-9]{9}) \+0000',fraction)
    assert m
    epoch = datetime(1970,1,1,tzinfo=timezone.utc)
    current = datetime.strptime(first,'%Y-%m-%d %H:%M:%S').replace(tzinfo=timezone.utc)
    delta = current-epoch
    return (delta.days*86400+delta.seconds)*1_000_000_000+int(m.group(1))

before = snapshot(path.lstat())
dev, ino, size, ctime, mtime = subprocess.run(
    ['/usr/bin/stat','--printf=%d\n%i\n%s\n%z\n%y\n','--',str(path)],
    capture_output=True,check=True,text=True,env={'PATH':'/usr/bin:/bin','LC_ALL':'C','TZ':'UTC'}
).stdout.splitlines()
gnu = [int(dev),int(ino),int(size),nanoseconds(ctime),nanoseconds(mtime)]
after = snapshot(path.lstat())
assert before == gnu == after
assert gnu[3]%1_000_000_000 or gnu[4]%1_000_000_000
print(json.dumps({'host':socket.gethostname(),'path':str(path),'field_order':['device','inode','size','ctime_ns','mtime_ns'],
                  'python_before':before,'gnu_stat':gnu,'python_after':after,'result':'pass'}, sort_keys=True))
PY
