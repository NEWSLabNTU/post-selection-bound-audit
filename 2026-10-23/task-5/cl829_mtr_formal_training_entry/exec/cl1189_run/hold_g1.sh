# CL1182 section 1 item 4: the twin of seed 06 would end after 12-15 03:00, so the zero instance of GPU1 gets HOLD; it finishes the row in hand first. One new empty file, no signal. usage: bash -s
set -eu; umask 077; W=/home/thsxw/mtr_formal_241/cl1138_gpu1/run_s06_gpu1b; echo "HOLD_START $(date -Iseconds)"
if [ -e $W/HOLD ]; then echo "HOLD is there already"; exit 3; fi
pgrep -u thsxw -f '[z]ero_queue.py 241g1 ' > /dev/null; set -C; echo "$(date -Iseconds) CL1182 section 1 item 4: twin extrapolated later than 12-15 03:00" > $W/HOLD; ls -l $W/HOLD; cat $W/HOLD; tail -n 2 $W/queue.log | cut -c1-200; echo HOLD_OK
