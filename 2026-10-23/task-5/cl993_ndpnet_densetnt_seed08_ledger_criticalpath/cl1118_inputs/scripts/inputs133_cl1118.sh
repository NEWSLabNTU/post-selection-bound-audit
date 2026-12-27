nvidia-smi --query-gpu=index,name,memory.used,utilization.gpu --format=csv,noheader
# CL1118 D-2, D-3, D-5, only reads on 133: the 08 launch record and wrapper, the window table, the history package
# (archive, folder, every payload digest), the descriptor copies, folder names, free space. No label file is opened.
set -eu
W=/mnt/p5plus/thsxw/ndpnet_densetnt_evalprep_20261203
B=/var/tmp/thsxw_dense08_root_20261211
export PYTHONDONTWRITEBYTECODE=1 OMP_NUM_THREADS=1 CUDA_VISIBLE_DEVICES=
echo "NOW $(date -Is) HOST $(hostname)"
echo "== DF"; df -B1 "$W" "$B"; findmnt -T "$W" -no SOURCE,TARGET,FSTYPE; findmnt -T "$B" -no SOURCE,TARGET,FSTYPE
echo "== 08 LAUNCH"
R=$B/runtime/full_densetnt_20261008
echo "LAUNCH_SHA $(sha256sum "$R/launch.json")"; echo "LAUNCH_B64 $(base64 -w 0 "$R/launch.json")"
echo "SUPERVISE_SHA $(sha256sum "$R/supervise.sh")"; echo "SUPERVISE_B64 $(base64 -w 0 "$R/supervise.sh")"
echo "WRAPPER_SHA $(sha256sum "$B/run_ledger_08_root.sh")"; echo "WRAPPER_B64 $(base64 -w 0 "$B/run_ledger_08_root.sh")"
echo "== NAMES W"; ls -la --time-style=full-iso "$W"
echo "== NAMES B"; ls -la --time-style=full-iso "$B"
echo "== NAMES native_v1"; ls -la --time-style=full-iso "$W/native_v1"
echo "== FEATURE NAMES"; find "$W" "$B" -path "$W/venv" -prune -o -path "$W/sources" -prune -o -iname '*feature*' -printf 'FEATURE_NAME %y %s %p\n'
echo "FEATURE_NAMES_DONE"
echo "== DESCRIPTORS"; for p in "$W/entry/scenario_descriptor_set.pb" "$W/entry_s08/scenario_descriptor_set.pb"; do echo "DESCRIPTOR $(stat -c '%s %y' "$p") $(sha256sum "$p")"; done
echo "PLACEMENT_SHA $(sha256sum "$W/input_placement.json")"; echo "PLACEMENT_B64 $(base64 -w 0 "$W/input_placement.json")"
echo "== ARCHIVE START $(date -Is)"
T=$W/native_history_complete_v1.tar
echo "ARCHIVE $(stat -c '%s %y' "$T") $(nice -n 19 sha256sum "$T")"
echo "== PAYLOADS START $(date -Is)"
nice -n 19 "$W/venv/bin/python" -B - <<'PY'
import gzip, hashlib, json
from pathlib import Path
r = Path('/mnt/p5plus/thsxw/ndpnet_densetnt_evalprep_20261203/native_v1')
raw = (r / 'windows.jsonl').read_bytes(); rows = [json.loads(x) for x in raw.decode().splitlines()]
print('TABLE_SHA', hashlib.sha256(raw).hexdigest(), 'BYTES', len(raw), 'ROWS', len(rows), 'DISTINCT', len({x['window_id'] for x in rows}))
bad = []; stream = hashlib.sha256()
for x in rows:
    z = (r / x['payload']).read_bytes()
    if hashlib.sha256(gzip.decompress(z)).hexdigest() != x['payload_sha256']: bad.append(x['window_id'])
    stream.update((x['payload'] + ' ' + hashlib.sha256(z).hexdigest() + '\n').encode())
files = [p for p in (r / 'payloads').iterdir()]
print('PAYLOADS_CHECKED', len(rows), 'DIFFERENT', len(bad), 'FILES', len(files), 'NOT_IN_TABLE', len({p.name for p in files} - {x['payload'].split('/')[-1] for x in rows}))
print('PAYLOAD_FILE_BYTES', sum(p.stat().st_size for p in files))
allf = [p for p in r.rglob('*') if p.is_file()]
print('FOLDER_FILES', len(allf), 'FOLDER_BYTES', sum(p.stat().st_size for p in allf), 'OTHER', sorted(str(p.relative_to(r)) for p in allf if p.parent.name != 'payloads'))
print('PAYLOAD_LIST_SHA', stream.hexdigest())
print('FIRST_ROW_FIELDS', json.dumps(sorted(rows[0])))
PY
echo "END $(date -Is)"
