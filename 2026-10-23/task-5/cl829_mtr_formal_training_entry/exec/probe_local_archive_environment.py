"""Read local CPU checkpoint-library availability and archive-volume free space."""

import importlib.util
import json
import platform
import shutil
import socket
import sys
from pathlib import Path


ROOT = Path(__file__).resolve().parent
result = {'interpreter': sys.executable, 'python': sys.version, 'platform': platform.platform(),
          'host': socket.gethostname(), 'archive_parent': str(ROOT), 'free_bytes': shutil.disk_usage(ROOT).free,
          'packages': {}}
for name in ('numpy', 'torch'):
    spec = importlib.util.find_spec(name)
    item = {'available': spec is not None, 'origin': spec.origin if spec is not None else None}
    if spec is not None:
        package = __import__(name)
        item['version'] = package.__version__
    result['packages'][name] = item
print(json.dumps(result, ensure_ascii=False, sort_keys=True))
