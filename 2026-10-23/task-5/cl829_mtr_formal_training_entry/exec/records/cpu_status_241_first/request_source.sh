nvidia-smi || exit $?
python3 -I -B - 241 <<'CL829_STATUS'
"""Read CPU scan progress indicators and task-owned completion markers."""

import json
import os
import subprocess
import sys
from datetime import datetime
from pathlib import Path


def main():
    host = sys.argv[1]
    task = Path('/mnt/disk1/thsxw/mtr_formal_243') if host == '243' else Path('/home/thsxw/cl722_supp06_20261129')
    markers = ['membership_v1/complete.json'] if host == '243' else ['training_identity_disclosure/summary.json']
    items = {name: (task / name).is_file() for name in markers}
    listing = subprocess.check_output(['ps', '-u', str(os.getuid()), '-o', 'pid=,ppid=,ni=,etime=,pcpu=,args='], text=True)
    processes = []
    for line in listing.splitlines():
        fields = line.split(None, 5)
        if len(fields) != 6 or fields[2] != '19' or not fields[5].endswith(' -I -B -'):
            continue
        pid = int(fields[0])
        data = {'pid': pid, 'ppid': int(fields[1]), 'nice': fields[2], 'elapsed': fields[3], 'cpu_percent': fields[4]}
        try:
            data['io'] = Path(f'/proc/{pid}/io').read_text()
        except OSError as problem:
            data['io_unavailable'] = problem.errno
        processes.append(data)
    print(json.dumps({'host': os.uname().nodename, 'time': datetime.now().astimezone().isoformat(),
                      'markers': items, 'matching_cpu_scans': processes}, sort_keys=True), flush=True)


if __name__ == '__main__':
    main()

CL829_STATUS
