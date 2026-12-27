nvidia-smi --query-gpu=uuid --format=csv,noheader
set -eu
date -Is
W=/mnt/disk1/thsxw/ndpnet_densetnt_evalprep_20261203
echo 'Expected: existing 06 runtime log and exit names for final readback'
find "$W/runtime" -maxdepth 2 -ipath '*06*' \( -name '*.log' -o -name '*.exit' -o -name 'exit.txt' -o -name '*formal*' \) -print
