"""Print the raw relative write calls from the exact retained trace wire."""

import base64
import json
import re
import zlib
from pathlib import Path


ROOT = Path(__file__).resolve().parent
for artifact in (ROOT / 'records/reference_smoke_access_r2/wire.jsonl').read_text(encoding='utf-8').splitlines():
    item = json.loads(artifact)
    for number, row in enumerate(zlib.decompress(base64.b64decode(item['zlib_base64'])).decode().splitlines(), 1):
        if re.search(r'\b(?:unlink|unlinkat|mkdir|rename|rmdir|link)\(', row):
            strings = re.findall(r'"([^"\n]*)"', row)
            if not any(value.startswith('/') for value in strings):
                print(json.dumps({'file': item['file'], 'line': number, 'raw': row,
                                  'old_empty_unlink_regex': bool(re.search(r'unlink\(""\) = -1 ENOENT', row))}))
