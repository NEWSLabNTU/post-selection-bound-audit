nvidia-smi --query-gpu=uuid,memory.used --format=csv,noheader
set -eu
date -Is
W=/mnt/disk1/thsxw/ndpnet_densetnt_evalprep_20261203
D="$W/runtime/ndp06_formal_20261209"
E="$HOME/ndpnet_densetnt_evalprep_20261203_s07_20261210/runtime_s07_formal_20261210"
echo "Expected 06 and 07: zero exit plus PASS readback and completion marker"
for R in "$D" "$E"; do
    if test "$R" = "$D"; then L="$R/production.log"; else L="$R/run.log"; fi
    stat -c '%n %w %y' "$L" "$R/exit.txt"
    cat "$R/exit.txt"
    grep -E '^(NDP0[67]_FORMAL_|\{"result":|LEDGER_RESULT )' "$L" | tail -4
done
