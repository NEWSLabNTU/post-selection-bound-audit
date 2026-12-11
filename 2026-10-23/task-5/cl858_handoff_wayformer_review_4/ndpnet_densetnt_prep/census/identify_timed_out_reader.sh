nvidia-smi || exit $?
python3 -I -B - <<'IDENTITY'
import datetime
import json
import os
from pathlib import Path

boot = next(int(line.split()[1]) for line in Path('/proc/stat').read_text().splitlines() if line.startswith('btime '))
procs = []
for task in Path('/proc').iterdir():
    if not task.name.isdecimal():
        continue
    try:
        if task.stat().st_uid != os.getuid():
            continue
        cmd = (task/'cmdline').read_bytes().split(b'\0')
        if cmd[:5] != [b'/mnt/evo/thsxw/womd_probe/env_stage0_py39_plan2/bin/python', b'-I', b'-B', b'-', b'']:
            continue
        stat = (task/'stat').read_text().rsplit(')', 1)[1].split()
        if int(stat[16]) != 19:
            continue
        start = boot + int(stat[19]) / os.sysconf('SC_CLK_TCK')
        links = {}
        for fd in (task/'fd').iterdir():
            key = os.readlink(fd)
            if key.startswith('/mnt/evo/thsxw/womd_train/raw/training/') or key == '/home/thsxw/mtr_formal_241/membership_v1/membership.jsonl' or (fd.name in ['0','1','2'] and key.startswith('pipe:')):
                links[fd.name] = key
        parent = Path('/proc') / stat[1]
        procs.append(dict(pid=int(task.name), parent=int(stat[1]), state=stat[0], ppid_name=(parent/'comm').read_text().strip(), start=datetime.datetime.fromtimestamp(start).astimezone().isoformat(), fds=links))
    except (FileNotFoundError, ProcessLookupError):
        continue
print('CENSUS_OWN_IDENTITY', json.dumps(procs, sort_keys=True))
IDENTITY
