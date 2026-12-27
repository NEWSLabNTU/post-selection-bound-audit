set -eu
python3 -IB - <<'PY'
import hashlib,sys
from pathlib import Path
f=Path('/home/thsxw/dense_main118_20261214/compare133_20261008/out/over.csv')
assert not f.is_symlink()
b=f.read_bytes()
assert hashlib.sha256(b).hexdigest()=='6d4847e792bc896fbd15a76d249d0996a52ee09057baef09e6bed1a5e55c6e64'
sys.stdout.buffer.write(b)
PY
