nvidia-smi --query-gpu=uuid,memory.used --format=csv,noheader
set -eu
date -Is
W=/mnt/disk1/thsxw/ndpnet_densetnt_evalprep_20261203
echo 'Expected: space in bytes for all three existing source roots and no 08 production process'
for R in "$W" "$HOME/ndpnet_densetnt_evalprep_20261203_s07_20261210" "${W}_s08_20261211"; do
    echo "$R"
    df -B1 --output=source,target,avail "$R"
done
S="${W}_s08_20261211"
cat "$S/exit.txt"
tail -1 "$S/production.log"
ps -u "$(id -u)" -o pid,etime,args | awk -v base="$S" 'index($0,base) && !/awk/ && /run_exact.sh|predict_ledger_243|readback_ledger.py/ {print $1,$2,$3}'
