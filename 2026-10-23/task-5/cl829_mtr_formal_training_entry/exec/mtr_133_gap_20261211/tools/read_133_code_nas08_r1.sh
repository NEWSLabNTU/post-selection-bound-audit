set -u
# CL1017-17 read-only on 133: (1) the readback function and its helpers in the own seed-07 runtime's entry.py (code only);
# (2) the key names of the seed-07 epoch-40 tensor receipt (no values); (3) the newest seed-08 NAS replica names.
D=/var/tmp/thsxw_mtr_womd07_133_20261211
date -Iseconds
E=$(find "$D/shared/code/derived" -path '*label_free_entry/work/entry.py' | head -n 1); echo "ENTRY $E $(sha256sum "$E" | cut -c1-16)"
awk '/^def readback/{p=1} p{print; n++} n>80{exit}' "$E"
grep -n "^def \|^FRAME\|^VERSION" "$E" | head -40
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
ls -la --time-style=+%m-%d_%H:%M /home/thsxw/labdrive_home/mtr_formal/womd_241_20261205/20261008 | tail -n 22 | cut -c1-160
echo CL1017_17_READ_CODE_END
