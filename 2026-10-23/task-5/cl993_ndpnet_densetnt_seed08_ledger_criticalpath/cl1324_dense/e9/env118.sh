set -eu
test "$(hostname)" = newslab-118-server
test "$(id -un)" = thsxw
date -Is
/home/thsxw/cl820/cl823/venv/bin/python -IB - <<'PY'
import hashlib,importlib.util,importlib.metadata,sys
from pathlib import Path
print(sys.executable,sys.version.split()[0],hashlib.sha256(Path(sys.executable).resolve().read_bytes()).hexdigest())
for module in ('numpy','cryptography'):
    spec=importlib.util.find_spec(module)
    print(module,importlib.metadata.version(module) if spec else 'absent')
PY
date -Is
