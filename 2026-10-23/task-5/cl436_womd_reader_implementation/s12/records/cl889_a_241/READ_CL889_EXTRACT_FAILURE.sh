set -eu
py=/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python
"$py" -I -B - <<'PYEOF'
from pathlib import Path
import hashlib
import json
import re

stage = Path('/mnt/evo/thsxw/cl436_a_dev35/stage')
for name in ('extract.err', 'extract.out'):
    p = stage / name
    if p.resolve() != p or not p.is_file():
        print(json.dumps({'artifact': name, 'present': False}))
        continue
    raw = p.read_bytes()
    out = {'artifact': name, 'sha256': hashlib.sha256(raw).hexdigest(), 'bytes': len(raw)}
    if name == 'extract.err' and raw:
        lines = raw.decode('utf-8', errors='replace').splitlines()
        last = lines[-1]
        tokens = re.fullmatch(r'([A-Za-z_][A-Za-z_0-9]*Error): (.*)', last)
        allowed = ('source', 'inventory', 'ledger', 'registered', 'binding')
        if tokens:
            out['exception'] = tokens[1]
            reason = tokens[2]
            if re.fullmatch("[A-Za-z 0-9_/-]{1,120}", reason) and reason.startswith(allowed):
                out['bounded_reason'] = reason
            elif tokens[1] == 'ModuleNotFoundError':
                module = re.fullmatch("No module named '([A-Za-z_0-9.]+)'", reason)
                if module:
                    out['module'] = module[1]
        for line in lines:
            match = re.fullmatch(r'  File "(/mnt/evo/thsxw/cl436_a_dev35/tools/[A-Za-z_0-9/.]+)", line ([0-9]+), in ([A-Za-z_0-9<>]+)', line)
            if match:
                out['last_tool_frame'] = {'path': match[1], 'line': int(match[2]), 'function': match[3]}
    print(json.dumps(out, sort_keys=True))
PYEOF
