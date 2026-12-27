set -u
# Read-only on 139 (2026-12-12): the identity and 241 checkpoint path written in the epoch-39 tensor receipt on the NAS,
# what trigger 4 has staged, and the measured sizes of the seed-07 ledgers against the free space. No writes, no signals.
R8=/var/tmp/thsxw_mtr_womd08_139_20261212
R7=/var/tmp/thsxw_mtr_womd07_139_20261210
NAS8=/home/thsxw/labdrive_home/mtr_formal/womd_241_20261205/20261008
echo "NOW $(date -Iseconds)"
"$R8/s07/runtime/bin/python" -I -B - "$NAS8/epoch=039-bc75ecbce4eb34e50.ckpt.replica.tensor_digests.json" <<'PYEOF'
import json, sys
r = json.load(open(sys.argv[1]))
print('RECEIPT039', json.dumps({k: r.get(k) for k in ('identity', 'checkpoint')}))
PYEOF
echo "STAGED $(cat "$R8/STAGED.json")"
for d in "$R7"/production/*/; do echo "SIZE $(du -sb "$d" | cut -f1) $(basename "$d")"; done
df -B1 --output=avail /var/tmp | tail -n 1 | sed 's/^/VARTMP_AVAIL /'
tail -n 2 "$R8/trig/s08.log" | cut -c1-300
timeout 60 ls "$NAS8"/ | grep -c '^epoch=040-' | sed 's/^/NAS_EPOCH040_FILES /'
echo READ139_RECEIPT_END
