set -euo pipefail
p=75882
python3 -I -S -B - "$p" <<'CL829_OWN_S2'
import os
import sys
from pathlib import Path
pid = int(sys.argv[1])
proc = Path('/proc') / str(pid)
expected = b'/home/thsxw/mtr_formal_241/womd_accept_20261202_01/run_womd_s2_241.py'
assert proc.stat().st_uid == os.getuid()
assert expected in (proc / 'cmdline').read_bytes().split(b'\0')
assert b'e8c7c4e971068269e1a71283753f70f45e1b89b6fa56ca7601298e673ba34685' in (proc / 'cmdline').read_bytes().split(b'\0')
print('CL829_S2_OWN_PROCESS', pid)
CL829_OWN_S2
kill -TERM "$p"
