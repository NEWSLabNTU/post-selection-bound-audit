python3 -I -B - <<'CENSUS_STOP'
import datetime
import json
import os
import select
import signal
from pathlib import Path

pid = 1107396
task = Path('/proc') / str(pid)
try:
    fd = os.pidfd_open(pid)
except ProcessLookupError:
    print('CENSUS_STOP already_exited')
    raise SystemExit(0)
try:
    boot = next(int(row.split()[1]) for row in Path('/proc/stat').read_text().splitlines() if row.startswith('btime '))
    stat = (task/'stat').read_text().rsplit(')', 1)[1].split()
    start = datetime.datetime.fromtimestamp(boot + int(stat[19])/os.sysconf('SC_CLK_TCK')).astimezone().isoformat()
    argv = (task/'cmdline').read_bytes().split(b'\0')
    pipes = [os.readlink(task/'fd'/str(i)) for i in range(3)]
    source = os.readlink(task/'fd/3')
    identity = (task.stat().st_uid == os.getuid() and int(stat[1]) == 1107169 and int(stat[16]) == 19
                and start == '2026-12-02T20:50:07.540000+08:00'
                and argv == [b'/mnt/evo/thsxw/womd_probe/env_stage0_py39_plan2/bin/python', b'-I', b'-B', b'-', b'']
                and pipes == ['pipe:[103954551]', 'pipe:[103953564]', 'pipe:[103953565]']
                and source == '/home/thsxw/mtr_formal_241/membership_v1/membership.jsonl')
    if not identity:
        print('CENSUS_STOP identity_changed_no_signal')
        raise SystemExit(2)
    signal.pidfd_send_signal(fd, signal.SIGTERM)
    watcher = select.poll()
    watcher.register(fd, select.POLLIN)
    print('CENSUS_STOP', json.dumps(dict(pid=pid, start=start, state_before=stat[0],
          sigterm_sent=True, exited_within_5s=bool(watcher.poll(5000)))), flush=True)
except (FileNotFoundError, ProcessLookupError):
    print('CENSUS_STOP candidate_exited_during_check')
finally:
    os.close(fd)
CENSUS_STOP
