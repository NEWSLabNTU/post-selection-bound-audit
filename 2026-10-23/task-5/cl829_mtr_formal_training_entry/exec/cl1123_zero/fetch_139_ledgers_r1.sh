set -u
# Read-only on 139: the formal LEDGER.jsonl of seeds 07 and 08 (digest list for arm V), compressed, base64; which processes hold the card (own or others, memory only).
echo "READ_START $(date -Iseconds) $(hostname)"
for s in 07:20261210 08:20261212; do f=/var/tmp/thsxw_mtr_womd${s%%:*}_139_${s#*:}/production/formal/LEDGER.jsonl; echo "LEDGER ${s%%:*} $(sha256sum < $f | cut -d' ' -f1) $(gzip -9 -c $f | base64 -w 0)"; done
nvidia-smi --query-compute-apps=pid,used_memory --format=csv,noheader | while IFS=, read -r p m; do u=$(ps -o user= -p "${p// /}" 2>/dev/null | tr -d ' '); [ "$u" = thsxw ] && o="own $(ps -o args= -p ${p// /} | cut -c1-90)" || o=other; echo "APP $m $o"; done
nvidia-smi --query-gpu=memory.used,memory.free,utilization.gpu --format=csv,noheader
echo "READ_END $(date -Iseconds)"
