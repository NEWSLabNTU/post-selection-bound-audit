#!/usr/bin/env bash
nvidia-smi --query-gpu=index,uuid,pci.bus_id,memory.used,memory.free,utilization.gpu --format=csv,noheader,nounits || exit 20
set -euo pipefail
exec /usr/bin/python3.10 -I -B -X utf8 - <<'PY'
import datetime, json, os, pwd, socket
f = os.statvfs("/tmp/cl770_production_recovery_acceptance_01")
print("CONTINUATION_SITE " + json.dumps(dict(host=socket.gethostname().split(".")[0],
      uid=os.getuid(), account=pwd.getpwuid(os.getuid()).pw_name, free_bytes=f.f_bavail * f.f_frsize,
      utc=datetime.datetime.now(datetime.timezone.utc).isoformat()), sort_keys=True))
PY
