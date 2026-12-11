#!/bin/bash
set -eu
umask 077
job=/tmp3/thsxw_wf/cl807/s06_nas_archive_followup
mkdir -p "$job"
cat > "$job/finish.py" <<'PY'
from pathlib import Path
from concurrent.futures import ThreadPoolExecutor
from hashlib import sha256
from datetime import datetime, timezone
import json, os, subprocess, time, shutil
src=Path('/tmp3/thsxw_wf/cl807/production_s20261006_r1')
mount=Path('/home/thsxw/labdrive_home')
dst=mount/'wayformer_cl807/production_s20261006_r1'
records=dst/'records'
manifest='PRODUCTION_PREDICTION_MANIFEST.json'
digest='a98a3807c68610eaaa583715930761281faa549c51ac459f3ffd4be1ab469ae8'
receipt=records/'ARCHIVE_VERIFIED.json'
pid=Path('/proc/3783834/stat')
def identity():
    try:
        fields=pid.read_text().rsplit(') ',1)[1].split()
        return fields[19] if fields[0]!='Z' else None
    except FileNotFoundError:
        return None
old=identity()
while old and identity()==old:
    time.sleep(55)
source=subprocess.check_output(['findmnt','-T',str(dst),'-no','SOURCE,FSTYPE'],text=True).split()
assert source==['thsxw@140.112.28.100:/home','fuse.sshfs']
if receipt.exists():
    v=json.loads(receipt.read_bytes())
    assert (v['manifest_sha256'],v['files'],v['verified_bytes'])==(digest,84640,141663396018)
    print(json.dumps(v),flush=True)
    raise SystemExit
raw=(src/'records'/manifest).read_bytes()
assert sha256(raw).hexdigest()==digest
if not (records/manifest).exists():
    (records/manifest).write_bytes(raw)
assert sha256((records/manifest).read_bytes()).hexdigest()==digest
rows=json.loads(raw)
data=dst/'data_production'
def verify(row):
    rel=row['path']
    path=data/rel
    def matches():
        return (path.is_file() and path.stat().st_size==row['bytes']
                and sha256(path.read_bytes()).hexdigest()==row['sha256'])
    if not matches():
        block=(src/'data_production'/rel).read_bytes()
        assert len(block)==row['bytes'] and sha256(block).hexdigest()==row['sha256'],rel
        path.parent.mkdir(exist_ok=True)
        tmp=path.with_suffix(path.suffix+'.archive-part')
        tmp.write_bytes(block)
        tmp.replace(path)
        assert matches(),rel
    return row['bytes']
with ThreadPoolExecutor(max_workers=4) as pool:
    total=sum(pool.map(verify,rows))
assert {str(p.relative_to(data)) for p in data.glob('*/*')}=={r['path'] for r in rows}
assert len(rows)==84640 and total==141663396018
v=dict(archive=str(dst),files=len(rows),verified_bytes=total,manifest_sha256=digest,verified_at=datetime.now(timezone.utc).isoformat(),method='SHA-256 and size of each destination file, exact member set')
receipt.write_text(json.dumps(v,indent=2)+'\n')
print(json.dumps(v),flush=True)
PY
nohup flock -n "$job/lock" python3 -u "$job/finish.py" </dev/null > "$job/result.log" 2>&1 &
echo "archive follow-up pid=$!"
