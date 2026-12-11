nvidia_smi_output=$(nvidia-smi 2>&1)
nvidia_smi_rc=$?
printf '%s\n' "$nvidia_smi_output" >&2
printf 'FIRST_NVIDIA_SMI_EXIT observed=%s\n' "$nvidia_smi_rc" >&2
if [ "$nvidia_smi_rc" -ne 0 ]; then
    if [ "$nvidia_smi_rc" -ne 14 ] ||
       [ "$(printf '%s\n' "$nvidia_smi_output" | awk '/^(WARNING|ERROR|Failed)/ { print }')" != 'WARNING: infoROM is corrupted at gpu 0000:01:00.0' ]; then
        exit "$nvidia_smi_rc"
    fi
fi
python3 -I -S -B - <<'CL829_ARCHIVE'
import base64, hashlib
from pathlib import Path
path = Path('/tmp3/thsxw_mtr_formal/nuplan_short_20261202_a/timing_non_strict/control/requests/epoch=002-bc4e5776dfc46423c.ckpt.archive_request.json')
if path.resolve(strict=True) != path or not path.is_file():
    raise ValueError('Pending request is not a canonical regular file')
raw = path.read_bytes()
if hashlib.sha256(raw).hexdigest() != '5c654b32773a708213c85758cc978c4ac4acbe9f8a6741a2054c0e9c72b15217':
    raise ValueError('Pending request digest changed')
print(base64.b64encode(raw).decode())

CL829_ARCHIVE
