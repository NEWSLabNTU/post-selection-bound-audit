set -euo pipefail
nvidia-smi -L
date -Ins
timeout 9s /usr/bin/python3 -I -S -B - 243 <<'CL722_PROBE'
"""Check the named 142 SSH endpoint without creating trust or forwarding keys."""

import json
import socket
import sys
import time


started = time.monotonic()
try:
    with socket.create_connection(('10.2.15.142', 22), timeout=6):
        pass
except OSError as exc:
    print('SUPP04_TCP_RESULT', json.dumps({'from': sys.argv[1], 'target': '10.2.15.142',
          'port': 22, 'status': 'unavailable', 'type': type(exc).__name__, 'error': str(exc),
          'seconds': time.monotonic() - started}))
    raise SystemExit(31)
print('SUPP04_TCP_RESULT', json.dumps({'from': sys.argv[1], 'target': '10.2.15.142',
      'port': 22, 'status': 'reachable', 'seconds': time.monotonic() - started}))
CL722_PROBE
date -Ins
