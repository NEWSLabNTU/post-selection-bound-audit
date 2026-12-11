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
path = Path('/home/thsxw/mtr_formal_241/control/cl829-mtr-womd-s20261006/acks/epoch=001-bafbf17cf9b164e91.ckpt.archive_ack.json')
if not path.parent.is_dir() or path.parent.resolve(strict=True) != path.parent:
    raise ValueError('Source acknowledgement directory is not canonical')
raw = base64.b64decode('eyJhcmNoaXZlX2NoZWNrcG9pbnQiOiJEOlxcQ29kZXhcXDIwMjYtMTAtMjNcXHRhc2stNVxcY2w4MjlfbXRyX2Zvcm1hbF90cmFpbmluZ19lbnRyeVxcZXhlY1xcY2hlY2twb2ludF9hcmNoaXZlXFx3b21kXzI0MVxcZm9ybWFsX3MyMDI2MTAwNlxcZXBvY2g9MDAxLWJhZmJmMTdjZjliMTY0ZTkxLmNrcHQiLCJhcmNoaXZlX2hvc3QiOiJMQVBUT1AtNzBBRVZBMzAiLCJhcmNoaXZlX3Jvb3QiOiJEOlxcQ29kZXhcXDIwMjYtMTAtMjNcXHRhc2stNVxcY2w4MjlfbXRyX2Zvcm1hbF90cmFpbmluZ19lbnRyeVxcZXhlY1xcY2hlY2twb2ludF9hcmNoaXZlXFx3b21kXzI0MVxcZm9ybWFsX3MyMDI2MTAwNiIsImNoZWNrcG9pbnRfc2hhMjU2IjoiZmM4YzBmMzE0YThiYzNhZDY2YjYyOTgzMDY0OTNiYTIwODM5MzZjMDk0NWQzNTBiNmE3ODg0OThjOWYwNWJiYiIsImNvbXBvbmVudHNfc2hhMjU2IjoiZWM5NGYwYjA2M2FhNTBhMzkyYTQzMzk3ODQ3MWQyN2RjOGYzOGYwMWYyYzRiZjUzYTk5OTllYzk4M2U4MGUzZiIsImlkZW50aXR5IjoiY2w4MjktbXRyLXdvbWQtczIwMjYxMDA2IiwibnVtcHkiOiIyLjAuMiIsIm9ic2VydmVkX3V0YyI6IjIwMjYtMTItMDVUMDE6NDA6MTcuMjM5MTgwKzAwOjAwIiwicGVyX3RlbnNvcl9lcXVhbCI6dHJ1ZSwicHJvdG9jb2xfY29kZV9zaGEyNTYiOiI4NjQ0MGZjMjQ4YmM5MzIxMzg2YWU3MDY1ZWY3NGE4MDIzNmJkNzQ4MzhlNDY4YmE1ZTY1NTMxODgwYThkNmQxIiwicmVjZWl2ZXJfY29kZV9zaGEyNTYiOiI0OWVjMDg2M2NhMjNjZjMzODJjZjRmNmRjOGI5ZjdiNWNhZDYxYTYwYzA3ZWFkYTVjODZjMzRjNTIzZDI5MDRjIiwicmVxdWVzdF9zaGEyNTYiOiJkMWNlYzhkOGZkNzNiYjkxYTNmNjU3OTkyMWIzZmU2YTYzNTEyMTljMThmMDY5OTlmYmU1ODVmYTE5ZWM5NjMzIiwic2NoZW1hIjoiY2w4MjktYXR0YWNoZWQtcmVwbGljYS12MSIsInRvcmNoIjoiMi44LjArY3B1In0K', validate=True)
if hashlib.sha256(raw).hexdigest() != '25badeedaa3051220a67ad60e6c674694abd0f423434606db8065345677d47c1':
    raise ValueError('Acknowledgement transfer digest differs')
part = Path(str(path) + '.part')
with part.open('xb') as handle:
    handle.write(raw)
    handle.flush()
    os.fsync(handle.fileno())
os.link(part, path)
print('ARCHIVE_ACKNOWLEDGEMENT_SHA256', hashlib.sha256(path.read_bytes()).hexdigest())

CL829_ARCHIVE
