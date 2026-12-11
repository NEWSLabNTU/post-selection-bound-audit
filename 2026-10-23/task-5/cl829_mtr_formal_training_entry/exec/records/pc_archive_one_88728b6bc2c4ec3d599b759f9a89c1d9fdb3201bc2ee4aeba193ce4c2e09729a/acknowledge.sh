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
import base64, hashlib, os
from pathlib import Path
path = Path('/tmp3/thsxw_mtr_formal/nuplan_short_20261202_a/native_b/control/acks/epoch=002-b2cf102a1bf56411e.ckpt.archive_ack.json')
if not path.parent.is_dir() or path.parent.resolve(strict=True) != path.parent:
    raise ValueError('Source acknowledgement directory is not canonical')
raw = base64.b64decode('eyJhcmNoaXZlX2NoZWNrcG9pbnQiOiJEOlxcQ29kZXhcXDIwMjYtMTAtMjNcXHRhc2stNVxcY2w4MjlfbXRyX2Zvcm1hbF90cmFpbmluZ19lbnRyeVxcZXhlY1xcY2hlY2twb2ludF9hcmNoaXZlXFxudXBsYW5fMTQyX3Nob3J0XzIwMjYxMjAyX2FcXG5hdGl2ZV9iXFxlcG9jaD0wMDItYjJjZjEwMmExYmY1NjQxMWUuY2twdCIsImFyY2hpdmVfaG9zdCI6IkxBUFRPUC03MEFFVkEzMCIsImFyY2hpdmVfcm9vdCI6IkQ6XFxDb2RleFxcMjAyNi0xMC0yM1xcdGFzay01XFxjbDgyOV9tdHJfZm9ybWFsX3RyYWluaW5nX2VudHJ5XFxleGVjXFxjaGVja3BvaW50X2FyY2hpdmVcXG51cGxhbl8xNDJfc2hvcnRfMjAyNjEyMDJfYVxcbmF0aXZlX2IiLCJjaGVja3BvaW50X3NoYTI1NiI6IjBmNGQ4Y2UyNDE0NGMwYjI2N2NkMTA3YTQyMmJhYzk4NzQ0NWIwMThlMjVkOWMyZjY1YTQzN2Y1M2E2MzkzMzgiLCJjb21wb25lbnRzX3NoYTI1NiI6ImI4MDllOWU4MzM5Yzc5NjczODEzOGQxOTViNzE0MzVkNzMyMmNkMzkzZWNmNTU0NzZlZmU3MThkMDQyNjc1Y2IiLCJpZGVudGl0eSI6ImNsODI5LW51cGxhbi0xNDItc2hvcnQtbmF0aXZlX2IiLCJudW1weSI6IjIuMC4yIiwib2JzZXJ2ZWRfdXRjIjoiMjAyNi0xMi0wMlQxNTo1NDoyNS45NDE4MzQrMDA6MDAiLCJwZXJfdGVuc29yX2VxdWFsIjp0cnVlLCJwcm90b2NvbF9jb2RlX3NoYTI1NiI6ImQxYmQ5OWM0YTA4ZmIxODU2ZmU4N2I3NzM4NDM1NTFmZTNmOWMyYjNkY2FmMjI4YTE2N2QxYTE1NmM5MDNjOWYiLCJyZWNlaXZlcl9jb2RlX3NoYTI1NiI6IjI5NWQxZjliZWZjY2Y1YWVmMWFiZjBkNTk1MjNlNjI5NjU0MDdjZGRhNGIwZTQwNDBiMDJjOTc5YjYxMDI2ZjIiLCJyZXF1ZXN0X3NoYTI1NiI6Ijg4NzI4YjZiYzJjNGVjM2Q1OTliNzU5ZjlhODljMWQ5ZmRiMzIwMWJjMmVlNGFlYmExOTNjZTRjMmUwOTcyOWEiLCJzY2hlbWEiOiJjbDgyOS1hdHRhY2hlZC1yZXBsaWNhLXYxIiwidG9yY2giOiIyLjguMCtjcHUifQo=', validate=True)
if hashlib.sha256(raw).hexdigest() != 'ae666801ea1f2cff0f8910543f1b708d65affae312d9d80fc423ca84bcbcedd4':
    raise ValueError('Acknowledgement transfer digest differs')
part = Path(str(path) + '.part')
with part.open('xb') as handle:
    handle.write(raw)
    handle.flush()
    os.fsync(handle.fileno())
os.link(part, path)
print('ARCHIVE_ACKNOWLEDGEMENT_SHA256', hashlib.sha256(path.read_bytes()).hexdigest())

CL829_ARCHIVE
