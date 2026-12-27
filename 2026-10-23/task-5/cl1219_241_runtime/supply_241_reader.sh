#!/bin/bash
set -eu
cd /var/tmp/thsxw_mtr08_move_133_20261214
/usr/bin/python3 -I -B - <<'PY'
from pathlib import Path
import base64,hashlib,os
pins={"nas_box.py":"7fc994803d59dbec99611d9d421587a8b27bccdc0372e4c9c5ab23032f5007e2","move_133.py":"4a524a88263795c92aa7d7dcedac5c6abdb872a6f0420f0b5fc05dc0244e40bb","move_s08.py":"b3eafad5e5536c3d34f29ffc8edcb6db736a746a7d94f2c82748b5d2c0bf9051","move_count.py":"269c7ea00b3a312a20d6ca9e6bfcc48cb6490ceef9fe56230b58b753d76506d3","reserve_rows.py":"3a89a63f07deb5493865140c888651fac97fb7457ae04e5b94f2bec16e2b2017","read_move_133.sh":"bed076f1c36a0e208dbc5143f500fd3eb82394d6172474aee980051e6e5117a1","read_move_139.sh":"e7531b72561345fb08b59297fa1700afc23313ee644744a62ad1c2534f51bb3d","read_move_241.sh":"aa449dcb4ea71329757de9650d48a2188bc61fbe526b98d286aeefd775337216","CONF_133.json":"87febf4fc7af0dff00b89da2c2ef4992c24eaa324b59c8c535873dbfddbb999d","CONF_133_DRY.json":"1a78f3cab0729331a4304feeb5e6529a285c4f82a426a7c7ac2eef051ff0a30e"}
assert str(Path.cwd())=='/var/tmp/thsxw_mtr08_move_133_20261214'
target='read_move_241.sh'
data=base64.b64decode('IyBDTDExNTQgc2VjdGlvbiAyLCByZWFkaW5nIG9ubHksIG9uIDI0MTogdGhlIGZpbmlzaGVkIHJ1biBvZiBzZWVkIDA2IChpdHMgdGltZXMpIGFuZCB0aGUgc3RhdGUgb2YgdGhlIHJ1biBvZiBzZWVkIDA4LgpSPS9ob21lL3Roc3h3L210cl9mb3JtYWxfMjQxL2NsMTEzOF9ncHUxClsgLWYgJFIvcnVuX3MwNi9xdWV1ZS5sb2cgXSAmJiBncmVwIC1FICcgWlFfKENMQUlNRUR8Tk9fUk9XfERPTkV8U1RPUCkgfF5SVU5fMjQxX0VORCcgJFIvcnVuX3MwNi9xdWV1ZS5sb2cgfCBjdXQgLWMxLTMwMCB8IHNlZCAncy9eL1pRIC8nCmZvciB3IGluIGdwdTAgZ3B1MWI7IGRvIFsgLWYgJFIvcnVuX3MwNl8kdy9xdWV1ZS5sb2cgXSAmJiBncmVwIC1FICcgWlFfKENMQUlNRUR8Tk9fUk9XfERPTkV8U1RPUCkgfF5SVU5fMjQxXycgJFIvcnVuX3MwNl8kdy9xdWV1ZS5sb2cgfCBjdXQgLWMxLTMwMCB8IHNlZCAicy9eL1pRXyR3IC8iOyBkb25lCmZvciB3IGluICIiIF9ncHUwIF9ncHUxYjsgZG8gRD0kUi9ydW5fczA2JHc7IFsgLWYgJEQvcXVldWUubG9nIF0gfHwgY29udGludWUKICBncmVwIC1FICcgWlFfKFNURVB8U1RFUF9FTkQpIDA2X3NlZ19bMC05XStfWzAtOV0rICcgJEQvcXVldWUubG9nIHwgY3V0IC1jMS0xMTAgfCBzZWQgInMjXiNTVEVQMDYgcnVuX3MwNiR3ICMiOyBncmVwIC1FICcgWlFfUk9XX0RPTkUgemVybyAwNiAnICREL3F1ZXVlLmxvZyB8IHNlZCAncy9eL0RPTkUwNiAvJwogIGZvciBsIGluICREL2xvZ3MvMDZfc2VnX1swLTldKl9bMC05XVswLTldLmxvZzsgZG8gY2FzZSAiJGwiIGluICpob3N0Y2hlY2sqKSA7OyAqKSBbIC1mICIkbCIgXSAmJiBncmVwICdeTk9JU0VfRU5EICcgIiRsIiB8IHRhaWwgLW4gMSB8IHNlZCAicyNeI05FTkQwNiBydW5fczA2JHcgJChiYXNlbmFtZSAiJGwiKSAjIiA7OyBlc2FjOyBkb25lOyBkb25lClsgLWYgJFIvczA4L3dhaXQubG9nIF0gJiYgdGFpbCAtbiA1ICRSL3MwOC93YWl0LmxvZyB8IGN1dCAtYzEtNDAwIHwgc2VkICdzL14vV0FJVDA4IC8nClsgLWYgJFIvczA4L3J1bl9zMDgvcXVldWUubG9nIF0gJiYgY3V0IC1jMS01MDAgJFIvczA4L3J1bl9zMDgvcXVldWUubG9nIHwgc2VkICdzL14vUlVOMDggLycKWyAtZiAkUi9zMDgvUk9XU19TMDguanNvbiBdICYmIGVjaG8gIlJPV1MwOCAkKHNoYTI1NnN1bSA8ICRSL3MwOC9ST1dTX1MwOC5qc29uIHwgY3V0IC1kJyAnIC1mMSkiCmVjaG8gIk5PVzA4ICQoZGF0ZSArJXMpIjsgZWNobyAiUkVBRF9FTkQgJChkYXRlIC1Jc2Vjb25kcykiCg==',validate=True)
sha=lambda b: hashlib.sha256(b).hexdigest()
assert sha(data)==pins[target]
for name,digest in pins.items():
    x=Path(name)
    if name!=target:
        assert not x.is_symlink() and x.is_file() and sha(x.read_bytes())==digest, name
p=Path(target)
if p.is_symlink() or p.exists():
    print('REFUSE_EXISTS',target)
    raise SystemExit(3)
os.umask(0o077)
with p.open("xb",buffering=0) as out:
    assert out.write(data)==len(data)
    os.fsync(out.fileno())
for name,digest in pins.items():
    x=Path(name)
    assert not x.is_symlink() and x.is_file() and sha(x.read_bytes())==digest, name
    print('MATCH',name,digest)
PY
date -Is
