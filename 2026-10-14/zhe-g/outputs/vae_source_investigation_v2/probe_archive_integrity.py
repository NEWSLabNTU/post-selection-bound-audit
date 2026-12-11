"""Read-only integrity/prefix check of the specific old transfer archive."""
import gzip
import hashlib
import json
from pathlib import Path
import sys

wsl = len(sys.argv) > 1 and sys.argv[1] == 'wsl'
path = Path('/home/thsxw/real-Skillformer-master/skillformer_cloud_transfer.tar.gz' if wsl else '/root/autodl-tmp/skillformer_cloud_transfer.tar.gz')
before = path.stat()
limit = 79_298_560 if wsl else before.st_size
digest = hashlib.sha256()
read = 0
with path.open('rb') as stream:
    while read < limit:
        block = stream.read(min(2_000_000, limit - read))
        if not block:
            break
        read += len(block)
        digest.update(block)
result = {'path': str(path), 'bytes': before.st_size, 'hashed_bytes': read,
          'sha256_of_hashed_bytes': digest.hexdigest(), 'prefix_only': wsl,
          'training': False, 'model_forward': False, 'file_writes': False}
if not wsl:
    expanded = 0
    try:
        with gzip.open(path, 'rb') as stream:
            while True:
                block = stream.read(2_000_000)
                if not block:
                    break
                expanded += len(block)
        result['gzip_complete'] = True
    except (OSError, EOFError) as error:
        result['gzip_complete'] = False
        result['gzip_error'] = {'type': type(error).__name__, 'message': str(error)[:240]}
    result['expanded_bytes_read_before_end_or_error'] = expanded
after = path.stat()
result['stat_unchanged'] = before.st_size == after.st_size and before.st_mtime_ns == after.st_mtime_ns
print(json.dumps(result, ensure_ascii=True, indent=2))
