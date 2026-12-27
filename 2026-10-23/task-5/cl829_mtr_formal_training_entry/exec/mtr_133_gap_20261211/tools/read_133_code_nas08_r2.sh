set -u
# CL1017-17 read-only on 133, r2 (r1 17363cd8 found no entry.py under shared/code/derived and awk then read the rest of
# the script from stdin, so nothing after it ran; r2 searches all of shared and gives awk and python /dev/null as stdin): (1) the readback function and its helpers in the own seed-07 runtime's entry.py (code only);
# (2) the key names of the seed-07 epoch-40 tensor receipt (no values); (3) the newest seed-08 NAS replica names.
D=/var/tmp/thsxw_mtr_womd07_133_20261211
date -Iseconds
E=$(find "$D/shared/" -name entry.py -path '*label_free_entry/work/*' 2>/dev/null | head -n 1); echo "ENTRY ${E:-none}"
if [ -n "$E" ]; then sha256sum "$E" < /dev/null | cut -c1-16
  awk '/^def readback/{p=1} p{print; n++} n>90{exit}' "$E" < /dev/null
  grep -n "^def \|^FRAME\|^VERSION" "$E" < /dev/null | head -40; fi
"$D/runtime/bin/python" -I -B - "$D/epoch=040-bc707b8aed7014791.ckpt.replica.tensor_digests.json" <<'PYEND'
import json, sys
d = json.load(open(sys.argv[1]))
print("RECEIPT_KEYS", sorted(d.keys()))
print("RECEIPT_IDENTITY", d.get("identity"))
print("RECEIPT_TOP_TYPES", {k: type(v).__name__ for k, v in d.items()})
for k, v in d.items():
    if not isinstance(v, (dict, list)):
        print("RECEIPT_SCALAR", k, str(v)[:120])
PYEND
ls -la --time-style=+%m-%d_%H:%M /home/thsxw/labdrive_home/mtr_formal/womd_241_20261205/20261008 < /dev/null | tail -n 22 | cut -c1-160
echo CL1017_17_READ_CODE_END
