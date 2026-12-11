set -eu
W=/mnt/p5plus/thsxw/ndpnet_densetnt_evalprep_20261203
mkdir -p "$W/runtime"
export PYTHONDONTWRITEBYTECODE=1
python3 -B - <<'PY'
from pathlib import Path
import hashlib,shutil,tarfile,json,gzip,os,datetime
w=Path('/mnt/p5plus/thsxw/ndpnet_densetnt_evalprep_20261203')
a=w/'native_history_complete_v1.tar'
s=Path('/home/thsxw/labdrive_home/ndpnet_densetnt_evalprep_20261203')/a.name
if not a.exists(): shutil.copyfile(s,a)
h=hashlib.sha256()
with a.open('rb') as f:
 for b in iter(lambda:f.read(8*1024*1024),b''):h.update(b)
assert a.stat().st_size==2661324800 and h.hexdigest()=='83db559aaeb17960ea9e345d8c14c1fd52449a1a7119bb7d71e3578bd71aa794'
print('ARCHIVE',h.hexdigest(),flush=True)
with tarfile.open(a) as t:
 members=t.getmembers()
 print('ARCHIVE_LAYOUT',[m.name for m in members[:5]],flush=True)
 for m in members:
  p=(w/m.name).resolve()
  assert p.is_relative_to(w) and not m.issym() and not m.islnk()
 t.extractall(w)
r=w/'native_v1'; index=r/'windows.jsonl'
assert hashlib.sha256(index.read_bytes()).hexdigest()=='7ebad77db0aa01e62e54ea1ddfd7ac60b07f1ac62f667f02bea2df6a30daff90'
rows=[json.loads(x) for x in index.read_text().splitlines()]
assert len(rows)==len({x['window_id'] for x in rows})==5858
for x in rows:
 p=(r/x['payload']).resolve(); assert p.is_relative_to(r)
 assert hashlib.sha256(gzip.decompress(p.read_bytes())).hexdigest()==x['payload_sha256']
report=dict(time=datetime.datetime.now().astimezone().isoformat(),windows=len(rows),payloads_verified=len(rows),archive_sha256=h.hexdigest(),extracted_bytes=sum(p.stat().st_size for p in r.rglob('*') if p.is_file()),free_bytes=shutil.disk_usage(w).free)
(w/'input_placement.json').write_text(json.dumps(report,indent=2)); print(json.dumps(report),flush=True)
PY
