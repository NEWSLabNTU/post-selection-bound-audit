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
path = Path('/tmp3/thsxw_mtr_formal/nuplan_short_20261202_a/native_a/control/acks/epoch=002-bac1a07feb39f4d63.ckpt.archive_ack.json')
if not path.parent.is_dir() or path.parent.resolve(strict=True) != path.parent:
    raise ValueError('Source acknowledgement directory is not canonical')
raw = base64.b64decode('eyJhcmNoaXZlX2NoZWNrcG9pbnQiOiJEOlxcQ29kZXhcXDIwMjYtMTAtMjNcXHRhc2stNVxcY2w4MjlfbXRyX2Zvcm1hbF90cmFpbmluZ19lbnRyeVxcZXhlY1xcY2hlY2twb2ludF9hcmNoaXZlXFxudXBsYW5fMTQyX3Nob3J0XzIwMjYxMjAyX2FcXG5hdGl2ZV9hXFxlcG9jaD0wMDItYmFjMWEwN2ZlYjM5ZjRkNjMuY2twdCIsImFyY2hpdmVfaG9zdCI6IkxBUFRPUC03MEFFVkEzMCIsImFyY2hpdmVfcm9vdCI6IkQ6XFxDb2RleFxcMjAyNi0xMC0yM1xcdGFzay01XFxjbDgyOV9tdHJfZm9ybWFsX3RyYWluaW5nX2VudHJ5XFxleGVjXFxjaGVja3BvaW50X2FyY2hpdmVcXG51cGxhbl8xNDJfc2hvcnRfMjAyNjEyMDJfYVxcbmF0aXZlX2EiLCJjaGVja3BvaW50X3NoYTI1NiI6IjJjMjc2MjIzZDliNGIxMmMwMzMyNTFkYTBmNWQxMmM0ZThjZjM4OTU3Nzk0ZTBkNzA2YzE4NGNiNGIyMThlY2QiLCJjb21wb25lbnRzX3NoYTI1NiI6IjMwNjMwMTI3MTBlYjkwMzk0OTQwZmMwZTkzMzgzMGQyMGZiYjE4NzY0NGYxNjI3ZmRlYWI5NjI2MWY4YjU3ZDEiLCJpZGVudGl0eSI6ImNsODI5LW51cGxhbi0xNDItc2hvcnQtbmF0aXZlX2EiLCJudW1weSI6IjIuMC4yIiwib2JzZXJ2ZWRfdXRjIjoiMjAyNi0xMi0wMlQxNTo1MDowMS4wODc0MTkrMDA6MDAiLCJwZXJfdGVuc29yX2VxdWFsIjp0cnVlLCJwcm90b2NvbF9jb2RlX3NoYTI1NiI6ImQxYmQ5OWM0YTA4ZmIxODU2ZmU4N2I3NzM4NDM1NTFmZTNmOWMyYjNkY2FmMjI4YTE2N2QxYTE1NmM5MDNjOWYiLCJyZWNlaXZlcl9jb2RlX3NoYTI1NiI6IjI5NWQxZjliZWZjY2Y1YWVmMWFiZjBkNTk1MjNlNjI5NjU0MDdjZGRhNGIwZTQwNDBiMDJjOTc5YjYxMDI2ZjIiLCJyZXF1ZXN0X3NoYTI1NiI6IjNmOGYxYTliMTExZTNiNjkzYWUyN2QzNjBkNjZmYWU3YjZiZjhmYTU3MzkyZjY5YWVlZDNlMzQ3NDk3MWRlZTYiLCJzY2hlbWEiOiJjbDgyOS1hdHRhY2hlZC1yZXBsaWNhLXYxIiwidG9yY2giOiIyLjguMCtjcHUifQo=', validate=True)
if hashlib.sha256(raw).hexdigest() != 'eea537980aa9a7a2069f9f7b76fd1b4d5d4095fa6b7d921e6b3660da8557576a':
    raise ValueError('Acknowledgement transfer digest differs')
part = Path(str(path) + '.part')
with part.open('xb') as handle:
    handle.write(raw)
    handle.flush()
    os.fsync(handle.fileno())
os.link(part, path)
print('ARCHIVE_ACKNOWLEDGEMENT_SHA256', hashlib.sha256(path.read_bytes()).hexdigest())

CL829_ARCHIVE
