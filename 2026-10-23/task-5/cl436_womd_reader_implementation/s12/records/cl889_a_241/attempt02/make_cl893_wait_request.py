"""Create a bounded foreground wait for this attempt's administrative records."""
import hashlib
from pathlib import Path


HERE = Path(__file__).resolve().parent
monitor = (HERE / 'READ_CL893_A_PROGRESS.sh').read_bytes()
if hashlib.sha256(monitor).hexdigest() != '99d8cb89a3eb97a34ad6309d6cbf6a341f0cd8f67df037bf6f25959efa9ba297':
    raise ValueError('approved administrative readback bytes differ')

wait = b"""set -eu
T=/mnt/evo/thsxw/cl436_a_dev35_02
signature() {
    for f in "$T/ADMISSION.jsonl" "$T/audit/20261006.jsonl" "$T/audit/20261007.jsonl" \
             "$T/audit/20261008.jsonl" "$T/audit/joint.jsonl"; do
        if test -f "$f"; then stat --printf='%s\\n' -- "$f"; else printf 'absent\\n'; fi
    done
}
initial="$(signature)"
stop=$((SECONDS+240))
while test ! -f "$T/CL893_A.exit" && test "$SECONDS" -lt "$stop"; do
    sleep 20
    if test "$(signature)" != "$initial"; then break; fi
done
"""
output = wait + monitor
with (HERE / 'WAIT_CL893_A_STATE.sh').open('xb') as f:
    f.write(output)
print(hashlib.sha256(output).hexdigest())
