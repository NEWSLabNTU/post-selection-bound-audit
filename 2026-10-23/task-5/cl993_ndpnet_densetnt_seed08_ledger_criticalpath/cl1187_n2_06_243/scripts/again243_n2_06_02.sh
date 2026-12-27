nvidia-smi --query-gpu=index,uuid,memory.used,memory.free,utilization.gpu --format=csv,noheader
# starts the same switch again after it ended; what is done is skipped. A YIELD file must be renamed first by whoever gives the card back.
set -eu
J=/mnt/disk1/thsxw/cl1180_ndpnet_n1zero243; W=/mnt/disk1/thsxw/cl1180_ndpnet_n1zero243/switch_n2_06; date -Is
if tmux has-session -t "=cl1187_switch" 2>/dev/null; then echo "REFUSED: session cl1187_switch exists"; exit 1; fi
(cd $J; sha256sum -c --quiet SUMS) || { echo "REFUSED: a program of the job differs"; exit 1; }; echo "505b1690c35852053f81382453a479aac523da92f510cc2a536fbc255c1e16a1  $J/SUMS" | sha256sum -c --quiet || { echo "REFUSED: SUMS is not the approved one"; exit 1; }
(cd $W; sha256sum -c --quiet SUMS) || { echo "REFUSED: a file of the switch differs"; exit 1; }; if test -e $J/YIELD; then echo "REFUSED: YIELD exists"; exit 1; fi
tmux new-session -d -s cl1187_switch "bash $W/switch_n2_06.sh >> $J/switch_n2_06.log 2>&1"; sleep 10; tmux ls; tail -5 $J/switch_n2_06.log | cut -c1-300; tail -2 $J/job_N1.log | cut -c1-200; date -Is
