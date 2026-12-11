set -euo pipefail
nvidia-smi -L
date -Ins
case $(hostname) in
    *241*) root=/home/thsxw/cl722_supp06_20261129 ;;
    *243*) root=/mnt/disk1/thsxw/cl722_supp06_20261129 ;;
    *) exit 20 ;;
esac
cd "$root"
/usr/bin/python3 -I -S -B - <<'PY'
import hashlib, json
from pathlib import Path

root = Path.cwd()
manifest = json.loads((root / 'build_bindings.json').read_bytes())
work = manifest['work']
totals = dict(complete=0, scheduled=len(work), records=0, expected_identity_rows=0, raw_h5_bytes=0, lzf_h5_bytes=0,
              native_seconds=0, pack_verified_seconds=0)
open_label = None
for item in work:
    label = item.get('batch', item.get('shard'))
    path = root / 'products' / label / 'complete.json'
    if not path.is_file():
        open_label = open_label or label
        continue
    if open_label:
        raise ValueError('Certified products are out of manifest order')
    raw = path.read_bytes()
    if not raw.endswith(b'\n'):
        open_label = open_label or label
        continue
    note = json.loads(raw)
    pack = note['pack']
    build = note['build']
    assert note['label'] == label and pack['records'] == build['mtr_count']
    totals['complete'] += 1
    totals['records'] += pack['records']
    totals['expected_identity_rows'] += build.get('identity_rows', build.get('wayformer_count'))
    totals['raw_h5_bytes'] += pack['raw_h5_bytes']
    totals['lzf_h5_bytes'] += pack['files']['0.h5']['bytes']
    totals['native_seconds'] += build['native_seconds']
    totals['pack_verified_seconds'] += pack['verified_wall_seconds']
    print('SUPP06_PRODUCT_CERTIFICATE', json.dumps({'product': label, 'certificate_sha256': hashlib.sha256(raw).hexdigest(),
          'records': build['mtr_count'], 'reference_rows': build.get('identity_rows', build.get('wayformer_count')),
          'native_seconds': build['native_seconds'], 'pack_seconds': pack['verified_wall_seconds'], 'pack': pack}, sort_keys=True), flush=True)
totals['first_pending'] = open_label
pid = (root / 'build.pid').read_text().strip()
totals['launcher_present'] = (Path('/proc') / pid).is_dir()
totals['terminal_marker'] = any(line.startswith('SUPP06_BUILD_COMPLETE ') for line in (root / 'build.log').read_text().splitlines())
print('SUPP06_CERTIFICATE_TOTAL', json.dumps(totals, sort_keys=True), flush=True)
PY
date -Ins
