"""Raw local diagnostic only; no pass/fail decisions, no remote access."""
from pathlib import Path
import json,locale,sys
C=Path(__file__).resolve().parent
print(json.dumps(dict(preferred_encoding=locale.getpreferredencoding(False),filesystem_encoding=sys.getfilesystemencoding())))
for name in ('assemble_r1_delivery.py','assemble_r1_delivery_final.py','records/diffs/assemble_r1_delivery_final.py.diff'):
    p=C/name;raw=p.read_bytes()
    print(json.dumps(dict(path=str(p),bytes=len(raw),near_error=repr(raw[5280:5360]))))
    for encoding in ('gbk','utf-8'):
        try:print(json.dumps(dict(path=str(p),encoding=encoding,decoded_characters=len(raw.decode(encoding)))))
        except UnicodeError as exc:print(json.dumps(dict(path=str(p),encoding=encoding,error=repr(exc))))
