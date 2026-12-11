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
path = Path('/home/thsxw/mtr_formal_241/womd_accept_20261202_01/archive_acks/epoch=001-b064834e4095e442a.ckpt.archive_ack.json')
if not path.parent.is_dir() or path.parent.resolve(strict=True) != path.parent:
    raise ValueError('Source acknowledgement directory is not canonical')
raw = base64.b64decode('eyJhcmNoaXZlX2NoZWNrcG9pbnQiOiJEOlxcQ29kZXhcXDIwMjYtMTAtMjNcXHRhc2stNVxcY2w4MjlfbXRyX2Zvcm1hbF90cmFpbmluZ19lbnRyeVxcZXhlY1xcY2hlY2twb2ludF9hcmNoaXZlXFx3b21kXzI0MVxcYWNjZXB0XzIwMjYxMjAyXzAxXFxlcG9jaD0wMDEtYjA2NDgzNGU0MDk1ZTQ0MmEuY2twdCIsImFyY2hpdmVfaG9zdCI6IkxBUFRPUC03MEFFVkEzMCIsImFyY2hpdmVfcm9vdCI6IkQ6XFxDb2RleFxcMjAyNi0xMC0yM1xcdGFzay01XFxjbDgyOV9tdHJfZm9ybWFsX3RyYWluaW5nX2VudHJ5XFxleGVjXFxjaGVja3BvaW50X2FyY2hpdmVcXHdvbWRfMjQxXFxhY2NlcHRfMjAyNjEyMDJfMDEiLCJjaGVja3BvaW50X3NoYTI1NiI6ImEyYTVkNWM0N2I3OTM5YmY4ZGMyNWUxMWJiNjhmN2ZhMzE5NzMwNzYyOTM3YjAzNGQzNmViYWYzNmU4NzQ0NGYiLCJjb21wb25lbnRzX3NoYTI1NiI6IjExOTliZTI3ZDFlMTQ2ODc2ZjkyM2M2NjIyYzkzNWQ4NmZjYzQwOWQ1ZDA1M2JmMDllOWFhMDE4NzhkZDk5NDkiLCJpZGVudGl0eSI6ImNsODI5LXdvbWQtMjQxLXRpbWluZy1ub24tc3RyaWN0IiwibnVtcHkiOiIyLjAuMiIsIm9ic2VydmVkX3V0YyI6IjIwMjYtMTItMDJUMDc6NDg6MDIuNjA5NDIwKzAwOjAwIiwicGVyX3RlbnNvcl9lcXVhbCI6dHJ1ZSwicHJvdG9jb2xfY29kZV9zaGEyNTYiOiI4NjQ0MGZjMjQ4YmM5MzIxMzg2YWU3MDY1ZWY3NGE4MDIzNmJkNzQ4MzhlNDY4YmE1ZTY1NTMxODgwYThkNmQxIiwicmVjZWl2ZXJfY29kZV9zaGEyNTYiOiI4MmQwMTJlNThhYzFlOTM4NTdkODQ5OGRjNWIzNDE0M2U3MjA0Y2VkYTc2YjExNTA4ZWQ4MGJkMThjNTk4YjViIiwicmVxdWVzdF9zaGEyNTYiOiIzNDIyNjY0NjdkNGFiYmYzMDdjMzQxNDU0ZTk2NWQ3NzY1MWY5MTZmMjUyYjM5OWZmOGRjMWY4NmFjNzZhZjJlIiwic2NoZW1hIjoiY2w4MjktYXR0YWNoZWQtcmVwbGljYS12MSIsInRvcmNoIjoiMi44LjArY3B1In0K', validate=True)
if hashlib.sha256(raw).hexdigest() != 'ee7365ee740206c5022d74ec5afeef9ddcb0f0fd7b24df3eb6ca2157dd338877':
    raise ValueError('Acknowledgement transfer digest differs')
part = Path(str(path) + '.part')
with part.open('xb') as handle:
    handle.write(raw)
    handle.flush()
    os.fsync(handle.fileno())
os.link(part, path)
print('ARCHIVE_ACKNOWLEDGEMENT_SHA256', hashlib.sha256(path.read_bytes()).hexdigest())

CL829_ARCHIVE
