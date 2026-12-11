#!/usr/bin/env bash
set -eu
nvidia-smi -L
exec /usr/bin/python3 -I -S -B - <<'CL788_PY'
from datetime import datetime
import json
from pathlib import Path

work = Path('/home/thsxw/cl788/full01_20261130_s05/full')
cache = work / 'cache'
found = [p for p in cache.iterdir() if p.suffix == '.npz' and p.is_file()] if cache.is_dir() else []
print('CL788_FULL_PROGRESS', json.dumps(dict(time=datetime.now().astimezone().isoformat(),
      request=(work / 'cache.request.json').is_file(), index=(cache / 'INDEX.json').is_file(),
      complete=(work / 'cache.receipt.json').is_file(), shards=len(found), expected_shards=2915), sort_keys=True))
CL788_PY
