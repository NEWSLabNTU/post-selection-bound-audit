nvidia-smi --query-gpu=uuid --format=csv,noheader
set -eu
date -Is
echo 'Expected only when active: own foreground export worker with nice 19'
ps -u "$(id -u)" -o pid,ni,stat,etime,time,args | awk '$6=="python3" && $7=="-I" && $8=="-B" && $9=="-" && $10~/^0[678]$/ && NF==10 {print}'
S=/mnt/disk1/thsxw/ndpnet_densetnt_evalprep_20261203_s08_20261211
grep '^NDP_LEDGER_PROGRESS ' "$S/production.log" | tail -1
if test -f "$S/exit.txt"; then cat "$S/exit.txt"; else echo PENDING; fi
