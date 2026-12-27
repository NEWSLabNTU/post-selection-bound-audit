nvidia-smi --query-gpu=index,name,memory.used,utilization.gpu --format=csv,noheader
# CL1091 items 1 and 4, only reads on 133: folder listing, size, time, digest and bytes (base64) of the three receipts, free space.
set -eu
echo "NOW $(date -Is) HOST $(hostname)"
A=/mnt/p5plus/thsxw/ndpnet_densetnt_evalprep_20261203
B=/var/tmp/thsxw_dense08_root_20261211
for D in $A/ledger_densetnt_20261006 $A/ledger_densetnt_20261007 $B/ledger_densetnt_20261008; do
echo "DIR $D"
ls -la --time-style=full-iso "$D"
echo "RECEIPT_STAT $(stat -c '%s %y %n' "$D/receipt.json")"
echo "RECEIPT_SHA $(sha256sum "$D/receipt.json")"
echo "RECEIPT_B64 $(base64 -w 0 "$D/receipt.json")"
done
echo "DF"
df -B1 $A $B
echo "END $(date -Is)"
