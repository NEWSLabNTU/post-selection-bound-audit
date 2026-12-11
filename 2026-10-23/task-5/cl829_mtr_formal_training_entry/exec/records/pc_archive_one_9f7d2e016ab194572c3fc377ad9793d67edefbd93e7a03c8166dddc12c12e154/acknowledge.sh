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
path = Path('/tmp3/thsxw_mtr_formal/nuplan_short_20261202_a/ref_a/control/acks/epoch=001-b1e7a797011844866.ckpt.archive_ack.json')
if not path.parent.is_dir() or path.parent.resolve(strict=True) != path.parent:
    raise ValueError('Source acknowledgement directory is not canonical')
raw = base64.b64decode('eyJhcmNoaXZlX2NoZWNrcG9pbnQiOiJEOlxcQ29kZXhcXDIwMjYtMTAtMjNcXHRhc2stNVxcY2w4MjlfbXRyX2Zvcm1hbF90cmFpbmluZ19lbnRyeVxcZXhlY1xcY2hlY2twb2ludF9hcmNoaXZlXFxudXBsYW5fMTQyX3Nob3J0XzIwMjYxMjAyX2FcXHJlZl9hXFxlcG9jaD0wMDEtYjFlN2E3OTcwMTE4NDQ4NjYuY2twdCIsImFyY2hpdmVfaG9zdCI6IkxBUFRPUC03MEFFVkEzMCIsImFyY2hpdmVfcm9vdCI6IkQ6XFxDb2RleFxcMjAyNi0xMC0yM1xcdGFzay01XFxjbDgyOV9tdHJfZm9ybWFsX3RyYWluaW5nX2VudHJ5XFxleGVjXFxjaGVja3BvaW50X2FyY2hpdmVcXG51cGxhbl8xNDJfc2hvcnRfMjAyNjEyMDJfYVxccmVmX2EiLCJjaGVja3BvaW50X3NoYTI1NiI6Ijg4M2JhNjQzOGE2M2IwOGM4Yzk3MDMzYjIyZDUxZTFiNzJmYmEyZjAxZTA5YzAxMTA2ZWU5ODFiYTJjNzExY2UiLCJjb21wb25lbnRzX3NoYTI1NiI6IjljYWY4ZGZiYWY3ZGNiNTFhMDMxNGE1NmEyNTFjM2NkZGEzZTQ0NTM3NTc3ZjU0YWQwMjFkM2E1NjFiZWQxYzEiLCJpZGVudGl0eSI6ImNsODI5LW51cGxhbi0xNDItc2hvcnQtcmVmX2EiLCJudW1weSI6IjIuMC4yIiwib2JzZXJ2ZWRfdXRjIjoiMjAyNi0xMi0wMlQxNTozMzozMy4yNDQyMDMrMDA6MDAiLCJwZXJfdGVuc29yX2VxdWFsIjp0cnVlLCJwcm90b2NvbF9jb2RlX3NoYTI1NiI6ImQxYmQ5OWM0YTA4ZmIxODU2ZmU4N2I3NzM4NDM1NTFmZTNmOWMyYjNkY2FmMjI4YTE2N2QxYTE1NmM5MDNjOWYiLCJyZWNlaXZlcl9jb2RlX3NoYTI1NiI6IjI5NWQxZjliZWZjY2Y1YWVmMWFiZjBkNTk1MjNlNjI5NjU0MDdjZGRhNGIwZTQwNDBiMDJjOTc5YjYxMDI2ZjIiLCJyZXF1ZXN0X3NoYTI1NiI6IjlmN2QyZTAxNmFiMTk0NTcyYzNmYzM3N2FkOTc5M2Q2N2VkZWZiZDkzZTdhMDNjODE2NmRkZGMxMmMxMmUxNTQiLCJzY2hlbWEiOiJjbDgyOS1hdHRhY2hlZC1yZXBsaWNhLXYxIiwidG9yY2giOiIyLjguMCtjcHUifQo=', validate=True)
if hashlib.sha256(raw).hexdigest() != 'dfb8f857422975798426e76dd44a70a9aaf509830f2df877fb09fb32c33e9b56':
    raise ValueError('Acknowledgement transfer digest differs')
part = Path(str(path) + '.part')
with part.open('xb') as handle:
    handle.write(raw)
    handle.flush()
    os.fsync(handle.fileno())
os.link(part, path)
print('ARCHIVE_ACKNOWLEDGEMENT_SHA256', hashlib.sha256(path.read_bytes()).hexdigest())

CL829_ARCHIVE
