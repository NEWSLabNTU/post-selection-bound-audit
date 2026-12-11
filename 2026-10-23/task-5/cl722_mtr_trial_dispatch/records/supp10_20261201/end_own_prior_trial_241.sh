nvidia-smi -L
set -euo pipefail
date -Ins
test "$(hostname)" = newslab-server-241
test "$(id -u)" = 1000090
cd /home/thsxw/cl722_supp06_20261129/supp09_owner_mount
test "$(cat trial_run01.pid)" = 3812457
printf '%s  %s\n' e37132da305ebf93c53896e1fe4e6688e8bf258b1c0d2d42b81b4d546da364de womd_owner_mount_241.py | sha256sum -c -
p=3812461
if test -f trial_run01.exit; then
    printf 'SUPP10_OLD_TRIAL_ALREADY_EXITED '; cat trial_run01.exit
else
    /usr/bin/python3 -I -S -B - <<'PY'
import os
import subprocess
from pathlib import Path


def read_args(pid):
    raw = (Path('/proc')/str(pid)/'cmdline').read_bytes()
    return [x.decode() for x in raw.split(b'\x00') if x]


expected = ['/usr/bin/python3', '-I', '-S', '-B', 'womd_owner_mount_241.py', 'trial',
            'da5b9fd62e896e899d59790ede22c8adc6200151582813c9f23996e2376421d1']
assert read_args(3812461) == expected
assert read_args(3812460) == ['timeout', '36h', 'nice', '-n', '19', 'ionice', '-c3', *expected]
parents = subprocess.check_output(['ps', '-p', '3812461,3812460,3812457', '-o', 'pid=,ppid=,uid='], text=True)
processes = {a: (b, uid) for a, b, uid in (map(int, l.split()) for l in parents.splitlines())}
assert os.getuid() == 1000090 and processes == {3812461: (3812460, 1000090), 3812460: (3812457, 1000090), 3812457: (1, 1000090)}
current = Path('trial_run01.log').read_text()
assert 'SUPP09_WAIT_FOR_QUIET_SLOT ' in current and 'SUPP09_FILE_START ' not in current
print('SUPP10_OLD_TRIAL_IDENTITY_CONFIRMED', sorted(processes), flush=True)
PY
    kill -TERM "$p"
    printf 'SUPP10_OLD_TRIAL_TERM_SENT %s\n' "$p"
    for i in 1 2 3 4 5 6 7 8 9 10; do
        if test -f trial_run01.exit; then break; fi
        sleep 1
    done
    test -f trial_run01.exit
    printf 'SUPP10_OLD_TRIAL_EXIT '; cat trial_run01.exit
    test ! -e "/proc/$p"
fi
if test -f verified.jsonl; then printf 'SUPP10_OLD_VERIFIED_FILES '; wc -l < verified.jsonl; fi
date -Ins
