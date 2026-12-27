set -eu
# CL1172 section 3, on 241, after send_reserve_139.sh said RESERVED_ALL_EIGHT: the eight rows on GPU0 in tmux, one program on the card, yielding to the multi-object WOMD run. usage: bash -s start | again
# again: the same list in the same work folder after a stop that was reported; finished rows are skipped. Deletes nothing, no signal, no labels.
umask 077; X=/home/thsxw/mtr_formal_241/cl1138_gpu1/pos06; cd $X; echo "ROWS_START $1 $(date -Iseconds)"
[ "$(sha256sum < PACKAGE_SHA256.txt | cut -d' ' -f1)" = 49176b4c3b4512f0fc56692d133374cf7a3cecfc1fe1c41e0fc61df0ec9352af ]; sha256sum -c --quiet --strict PACKAGE_SHA256.txt; echo PACKAGE_OK
[ "$(sha256sum < run/CHECK_PASS.json | cut -d' ' -f1)" = c4bab3d625719a490bcb382b0263b9ae1bcd5833bd751c28515e1a52d8282250 ]; echo CHECK_OF_THIS_CARD_OK
if tmux has-session -t "=mtr06_pos_rows" 2>/dev/null || pgrep -u thsxw -f "$X/pkg/pos_queue.py" > /dev/null; then echo "REFUSED it runs"; exit 3; fi
case "$1" in start) [ ! -e ROWS.json ]; printf '%s' '{"rows": [["06", "amp3_3p0m", "seg_0000_0750"], ["06", "amp3_3p0m", "seg_0750_1500"], ["06", "amp3_3p0m", "seg_1500_2250"], ["06", "amp3_3p0m", "seg_2250_3000"], ["06", "amp3_3p0m", "seg_5250_5858"], ["06", "amp3_3p0m", "seg_4500_5250"], ["06", "amp3_3p0m", "seg_3750_4500"], ["06", "amp3_3p0m", "seg_3000_3750"]]}' > ROWS.json; echo >> ROWS.json ;; again) [ -e rows.log ] ;; *) exit 3 ;; esac
[ "$(sha256sum < ROWS.json | cut -d' ' -f1)" = fc4ad0ff20aaca7ea780e80697f10742df85934a37ab174a83d861c854a73ed5 ]
tmux new-session -d -s mtr06_pos_rows -c $X "/usr/bin/python3 -I -B $X/pkg/pos_queue.py $X/pkg/CONFIG_POS06.json rows $X/ROWS.json fc4ad0ff20aaca7ea780e80697f10742df85934a37ab174a83d861c854a73ed5 2>&1 | tee -a rows.log"
sleep 45; tail -n 8 rows.log | cut -c1-300; nvidia-smi --query-gpu=index,memory.used,memory.free,utilization.gpu --format=csv,noheader; echo "ROWS_END $(date -Iseconds)"
