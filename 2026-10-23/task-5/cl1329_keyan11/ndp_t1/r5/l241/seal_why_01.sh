# Read-only: the early-seal failure messages of r07 (research 11, 2026-12-24).  From admin/result.json seal_log only:
# seed, stage, and the message with every digit replaced by '#' (my own module's messages are fixed words; masking keeps
# any number out of the output).  Also the scene field names the seal check compares (names only, from seal36's own
# constant in the deployed kit) and the deployed seal36 digest.  Writes nothing; no output file is opened.
A=NDPNet-T1-REHEARSAL-r07
R=/home/thsxw/cl1330_ndp_t1_$A
sha256sum "$R/t1/seal36.py" | awk '{print "SEAL36_SHA", $1}'
/usr/bin/python3 -I -B - "$R" <<'PY'
import json, re, sys
from pathlib import Path
R = Path(sys.argv[1])
r = json.loads((R / 'admin/result.json').read_text(encoding='utf-8'))
for x in r.get('seal_log') or []:
    msg = re.sub(r'[0-9]', '#', str(x[2]) if len(x) > 2 else '')[:160]
    print('SEAL', str(x[0])[:12], str(x[1])[:40], '|', msg)
for k in ('win_log', 'flags_log', 'fde_log'):
    for x in r.get(k) or []:
        print(k.upper(), re.sub(r'[0-9]', '#', ' '.join(map(str, x)))[:160])
PY
date '+DATE %F %T %z'
