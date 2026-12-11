#!/bin/bash
set -eu
umask 077
base=/tmp3/thsxw_wf/cl807/production_s20261006_r1
mount=/home/thsxw/labdrive_home
dest=$mount/wayformer_cl807/production_s20261006_r1
manifest=records/PRODUCTION_PREDICTION_MANIFEST.json
hash=a98a3807c68610eaaa583715930761281faa549c51ac459f3ffd4be1ab469ae8
test "$(findmnt -T "$mount/wayformer_cl807" -no SOURCE,FSTYPE)" = "thsxw@140.112.28.100:/home fuse.sshfs"
test "$(sha256sum "$base/$manifest" | cut -d' ' -f1)" = "$hash"
mkdir -p "$dest/data_production" "$dest/records"
rsync -r --partial -- "$base/data_production/" "$dest/data_production/"
rsync -r -- "$base/$manifest" "$dest/records/"
python3 - "$dest" "$hash" <<'PY'
import datetime, hashlib, json, os, sys
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
dest = Path(sys.argv[1])
raw = (dest/'records/PRODUCTION_PREDICTION_MANIFEST.json').read_bytes()
assert hashlib.sha256(raw).hexdigest() == sys.argv[2]
rows = json.loads(raw)
root = dest/'data_production'
names = {r['path'] for r in rows}
actual = {str(p.relative_to(root)) for p in root.glob('*/*')}
assert names == actual and len(rows) == len(names) == 84640
def verify(r):
    p = root/r['path']
    b = p.read_bytes()
    if len(b) != r['bytes'] or hashlib.sha256(b).hexdigest() != r['sha256']:
        raise ValueError(str(p))
    return len(b)
with ThreadPoolExecutor(max_workers=4) as pool:
    size = sum(pool.map(verify, rows))
assert size == 141663396018
receipt = dict(archive=str(dest), files=len(rows), verified_bytes=size, manifest_sha256=sys.argv[2], verified_at=datetime.datetime.now(datetime.timezone.utc).isoformat(), method='SHA-256 and size of each destination file, exact member set')
print(json.dumps(receipt),flush=True)
(dest/'records/ARCHIVE_VERIFIED.json').write_text(json.dumps(receipt,indent=2)+'\n')
PY
