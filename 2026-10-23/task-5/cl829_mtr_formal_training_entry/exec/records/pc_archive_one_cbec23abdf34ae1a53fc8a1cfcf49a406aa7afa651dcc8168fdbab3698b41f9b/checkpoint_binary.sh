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
import hashlib, sys
from pathlib import Path
path = Path('/tmp3/thsxw_mtr_formal/nuplan_short_20261202_a/timing_non_strict/runs/cl829-nuplan-142-short-timing_non_strict-a/checkpoints/epoch=001-bc4e5776dfc46423c.ckpt')
def digest():
    value = hashlib.sha256()
    with path.open('rb') as handle:
        for block in iter(lambda: handle.read(2**20), b''):
            value.update(block)
    return value.hexdigest()
if path.resolve(strict=True) != path or not path.is_file() or path.stat().st_size != 783998301 or digest() != '732fdac85fc598625eaac3892e783019efc162a6a787d67649a280f6a5b351fd':
    raise ValueError('Source checkpoint bytes differ before transfer')
with path.open('rb') as handle:
    for block in iter(lambda: handle.read(2**20), b''):
        sys.stdout.buffer.write(block)
sys.stdout.buffer.flush()
if digest() != '732fdac85fc598625eaac3892e783019efc162a6a787d67649a280f6a5b351fd':
    raise ValueError('Source checkpoint changed during transfer')

CL829_ARCHIVE
