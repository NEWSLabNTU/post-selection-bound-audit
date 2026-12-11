"""CL528 section 1 step 3: is the freeze held?  Reads three saved records; prints each item; exit 1 on any difference.
usage: python s11_hold_judge_v1.py LOG_DIR_OF_THE_SEND LOOK_RECORD
References are read from the ruling and from the send guard's own log, not typed: the approved SHA, the request SHA, the remote rc.
Compared (14 items): three about the send, eleven about the look afterwards.  Not compared: that the repack daemon honours the file (code and
stand-in drill only: records/s09_hold_drill_1.txt)."""
import hashlib
import json
import pathlib
import re
import sys

H = pathlib.Path(__file__).resolve().parent.parent
rule = (H.parent / 'cl528_cl471_hold_and_move/RULING_CL471_HOLD_AND_MOVE.md').read_text(encoding='utf-8')
approved = re.search(r'^\| 候选脚本 \|.*?`([0-9a-f]{64})`', rule, re.M).group(1)
d = H / 'remote/ssh142_log' / sys.argv[1]
meta = json.loads((d / 'meta.json').read_text(encoding='utf-8'))
out = (d / 'stdout.txt').read_text(encoding='utf-8').strip()
look = (H / sys.argv[2]).read_text(encoding='utf-8').replace('\r\n', '\n')
items = [
    ('request sha is the approved one', meta['request_sha256'] == approved == hashlib.sha256((H / 'remote/hold_sums_v1.sh').read_bytes()).hexdigest()),
    ('remote rc 0', meta['rc'] == 0),
    ('word HOLD_PLACED', out.startswith('HOLD_PLACED ') and '\n' not in out),
    ('hold is a regular file', 'hold present regular thsxw' in look),
    ('sums absent', 'absent /tmp3/thsxw_wf/repack/lzf/SHA256SUMS_LZF.txt\n' in look),
    ('sums .part absent', 'absent /tmp3/thsxw_wf/repack/lzf/SHA256SUMS_LZF.txt.part\n' in look),
    ('train absent', 'absent /tmp3/thsxw_wf/train\n' in look),
    ('four f20 files absent', len(re.findall(r'^absent /home/thsxw/wf_train/frozen/', look, re.M)) == 4),
    ('only the hold is *.running', 'running_markers [HOLD_CL522.running ]' in look),
    ('one v3.1 daemon', 'daemon_pids [1176095 ]' in look),
    ('repack daemon alive', 'repack_pids [978136 ]' in look),
    ('state unchanged', 'state d1e5a613afe3a6af65b2753d17dfeffebb80b300762db8600cdae3af87ee4e8a' in look),
    ('acceptance 0001 unchanged', 'acceptance_0001 6afccd1c62bb0be031c5b5b73ce5f009eb35412d64a87624fb07e27e7070514c' in look),
    ('look complete', 'END_HOLD_LOOK' in look and re.search(r'\[ssh_log\] #\d+ host=10\.2\.15\.142 rc=0', look) is not None),
]
for name, ok in items:
    print('%s %s' % ('OK  ' if ok else 'DIFF', name))
bad = sum(not ok for _, ok in items)
print('%s compared=%d differences=%d' % ('HELD' if not bad else 'NOT_CONFIRMED', len(items), bad))
raise SystemExit(1 if bad else 0)
