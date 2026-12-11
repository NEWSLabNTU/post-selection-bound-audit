set -eu
R=/home/thsxw/ndpnet_densetnt_evalprep_20261203
B=/mnt/renegade/thsxw/ndpnet_densetnt_evalprep_20261203/buffered_v1
export CUDA_VISIBLE_DEVICES= PYTHONDONTWRITEBYTECODE=1 OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1
cd "$R"
ionice -c2 -n7 nice -n 19 /home/thsxw/cl820/cl823/venv/bin/python -B readback_118.py "$B/native_v1" "$R/indexes" "$R/scenario_descriptor_set.pb"
ionice -c2 -n7 nice -n 19 python3 -B - <<'PY'
from pathlib import Path
import hashlib,json,shutil,datetime
src=Path('/mnt/renegade/thsxw/ndpnet_densetnt_evalprep_20261203/buffered_v1/native_v1.tar')
dst=Path('/home/thsxw/labdrive_home/ndpnet_densetnt_evalprep_20261203/native_history_complete_v1.tar')
h=hashlib.sha256()
with src.open('rb') as f,dst.open('xb') as out:
    while True:
        b=f.read(8*1024*1024)
        if not b:break
        h.update(b);out.write(b)
print('SHARED_ARCHIVE',json.dumps(dict(time=datetime.datetime.now().astimezone().isoformat(),path=str(dst),bytes=dst.stat().st_size,source_sha256=h.hexdigest(),space=shutil.disk_usage(dst.parent)._asdict())))
PY

