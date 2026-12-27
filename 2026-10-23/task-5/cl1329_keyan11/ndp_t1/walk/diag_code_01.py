"""Diagnose entry30.version() refusing the PC build: compare main.code() (pcl04 tree) with pcl04/code.json.
Prints counts, the digest of the serialized main.code(), and any entry that differs (names only)."""
import hashlib, json, sys
from pathlib import Path

root = Path(sys.argv[1]).resolve()
sys.path[:0] = [str(root / 'tree/cl436_womd_reader_implementation/k31_cl1027/cl1257_main'), str(root)]
import main
code = main.code()
raw = json.dumps(code, sort_keys=True, separators=(',', ':')).encode() + b'\n'
file_raw = (root / 'code.json').read_bytes()
manifest = json.loads(file_raw)
print('main.code()', len(code), hashlib.sha256(raw).hexdigest())
print('code.json  ', len(manifest), hashlib.sha256(file_raw).hexdigest(), 'bytes equal:', raw == file_raw)
print('differ', sorted(k for k in code if manifest.get(k) != code[k]))
print('only code()', sorted(set(code) - set(manifest)), '| only file', sorted(set(manifest) - set(code)))
