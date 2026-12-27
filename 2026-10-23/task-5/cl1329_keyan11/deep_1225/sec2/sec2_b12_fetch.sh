# Research 11, 2026-12-25: print the bound B1 writer code (KIT24.json $.code/cl1306_keyan10/dense/b12.py, 77782cd9)
# as base64 on one line, with its size and digest, for the file:line answer of note 7d7475b5 section 2 item 2.  Code
# only; no data file is opened.  Read-only.
set -u
F=/home/thsxw/womd_recv_v1/DenseTNT_CL1312_AB/code/cl1306_keyan10/dense/b12.py
echo "STEP host $(date '+%F %T %z')"
echo "FILE $F $(stat -c %s "$F") $(sha256sum "$F" | awk '{print $1}')"
printf 'B64 '
base64 -w0 "$F"
printf '\n'
date '+DATE %F %T %z'
