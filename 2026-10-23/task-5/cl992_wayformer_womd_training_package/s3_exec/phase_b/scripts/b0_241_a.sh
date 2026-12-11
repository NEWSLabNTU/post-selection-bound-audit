#!/bin/bash
# CL992-S3 phase B preparation, 241 read-only probe 1 (acceptance 7ff9cd05 S4).
# Reads: /home/thsxw/cl133/E (list, SHA-256 of the seven E files of CL211 writer_bindings.json),
#        /home/thsxw/cl133/code/run_full_autobot_h5.py (SHA-256); prints the eight files as one base64 tar for the PC copy;
#        df -B1, free -b; existence of /mnt/evo/thsxw/womd_train/cl992_s3.
# Writes nothing.  Names with truth/sealed/confirmation/judgement, folders ending in _s or with a digit followed by s are not printed.
set -u
export LC_ALL=C
echo "=== clock"; date '+%F %T %z'; hostname
echo "=== df"; df -B1 /mnt/evo /home /tmp 2>&1
echo "=== free"; free -b
echo "=== cl992_s3"; ls -ld /mnt/evo/thsxw/womd_train/cl992_s3 2>&1
/usr/bin/python3 -I -S -B - <<'PY'
import os, re
from datetime import datetime
BAD = re.compile(r'(?i)(truth|sealed|confirmation|judgement)|真值|封存')
BADDIR = re.compile(r'(?i)(_s$|\ds)')
def stamp(t): return datetime.fromtimestamp(t).astimezone().isoformat(timespec='seconds')
for d in ('/home/thsxw/cl133/E', '/home/thsxw/cl133/code'):
    hidden = 0
    for e in sorted(os.scandir(d), key=lambda e: e.name):
        isdir = e.is_dir(follow_symlinks=False)
        if BAD.search(e.name) or (isdir and BADDIR.search(e.name)):
            hidden += 1; continue
        st = e.stat(follow_symlinks=False)
        print('LS', d, 'd' if isdir else 'l' if e.is_symlink() else 'f', e.name, st.st_size, stamp(st.st_mtime))
    print('LS_HIDDEN', d, hidden)
PY
echo "=== sha256"
cd /home/thsxw/cl133/E && sha256sum corrected_target_gate.py external_approval_contract.py frozen_sample_expectations.py ledger_client.py native_h5_ledger_adapter.py reservation_semantics_v1.py run_dynamic_autobot_sample.py
sha256sum /home/thsxw/cl133/code/run_full_autobot_h5.py
echo "=== tar.b64 begin"
tar -C /home/thsxw/cl133 -cf - E/corrected_target_gate.py E/external_approval_contract.py E/frozen_sample_expectations.py E/ledger_client.py E/native_h5_ledger_adapter.py E/reservation_semantics_v1.py E/run_dynamic_autobot_sample.py code/run_full_autobot_h5.py | base64 -w 0
echo
echo "=== tar.b64 end"
date '+%F %T %z'
