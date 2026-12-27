set -eu
# CL1172 section 1, on 241 after install_r3.sh 241_06: the zero rows of seed 06 go on on GPU1. STOP_ALL of the claim table (written 11:32 for the limit of check R) gets another name, nothing is deleted.
# usage: bash -s resume        renames STOP_ALL, starts the instance 241g1 again in its own work folder (its row seg_0750_1500 goes on after window 760); the main queue, if it has ended, again too
#        bash -s release_g0    only when the instance 241g0 of GPU0 has ended without computing: its claim "zero 06 0 750" is put aside, so that GPU1 takes the row
umask 077
X=/home/thsxw/mtr_formal_241/cl1138_gpu1; C=$X/run_s06; N=$X/r3_cl1172; echo "RESUME_START $1 $(date -Iseconds)"
cd $X/pkg; sha256sum -c --quiet --strict PACKAGE_SHA256_R3.txt; echo PACKAGE_OK
case "$1" in
resume)
  grep -q '^241g1 .* zero 06 750 1500: __ZERO_CHECK_FAILED .*_R_: ' $C/STOP_ALL; grep -q '_top1_differs_: 0_' $C/STOP_ALL; grep -q 'ZQ_STOP zero 06 750 1500: .*"V": {"actions": [0-9]*, "formal_sha256": "[0-9a-f]*", "pass": true' $X/run_s06_gpu1b/queue.log; echo "STOP_ALL is the limit of check R, V passed, Top-1 the same"; [ ! -e $N ]
  if tmux has-session -t "=mtr06_gpu1b_run" 2>/dev/null || pgrep -u thsxw -f '[z]ero_queue.py 241g1 ' > /dev/null; then echo "REFUSED 241g1 runs"; exit 3; fi
  [ "$(nvidia-smi -i 1 --query-gpu=memory.free --format=csv,noheader,nounits)" -ge 12288 ]
  mkdir $N; cat > $N/run_241_r3.sh <<'Q'
set -u; umask 077
X=/home/thsxw/mtr_formal_241/cl1138_gpu1; cd $X/pkg || exit 3
sha256sum -c --quiet --strict PACKAGE_SHA256_R3.txt || { echo "RUN_REFUSED package digests"; exit 3; }
case "${1:-}" in main) H=241; C=CONFIG_241.json; W=$X/run_s06; T=RUN_241_END ;; gpu1b) H=241g1; C=$X/fix_cert32_r2/CONFIG_241_GPU1B.json; W=$X/run_s06_gpu1b; T=RUN_241_GPU1B_END ;; *) exit 3 ;; esac
/usr/bin/python3 -I -B zero_queue.py $H $C 2>&1 | tee -a "$W/queue.log"
echo "$T rc ${PIPESTATUS[0]} $(date -Iseconds)" | tee -a "$W/queue.log"
Q
  mv -n $C/STOP_ALL $C/STOP_ALL_20261214_R_LIMIT_lifted_by_CL1172; [ ! -e $C/STOP_ALL ]
  tmux new-session -d -s mtr06_gpu1b_run -c $X/pkg "bash $N/run_241_r3.sh gpu1b"; echo "STARTED gpu1b"
  if ! pgrep -u thsxw -f '[z]ero_queue.py 241 ' > /dev/null && grep -q 'ZQ_ROW_DONE order 06' $C/queue.log; then tmux new-session -d -s mtr06_gpu1_run -c $X/pkg "bash $N/run_241_r3.sh main"; echo "STARTED main"; else echo "MAIN still runs, or its order row is not done: left alone"; fi
  sleep 45; tail -n 4 $X/run_s06_gpu1b/queue.log | cut -c1-260; tail -n 2 $C/queue.log | cut -c1-260 ;;
release_g0)
  if pgrep -u thsxw -f '[z]ero_queue.py 241g0 ' > /dev/null; then echo "REFUSED 241g0 is alive"; exit 3; fi
  grep -q '^241g0-1 241g0 ' $C/claims/zero__06__0__750; [ ! -e $X/out/s06_zero/zero/writing_241g0/seg_0000_0750 ]; [ ! -e $X/out/s06_zero/zero/seg_0000_0750 ]
  mkdir -p $C/claims_given_back; mv -n $C/claims/zero__06__0__750 $C/claims_given_back/zero__06__0__750; [ ! -e $C/claims/zero__06__0__750 ]; echo RELEASED ;;
*) exit 3 ;;
esac
ls $C/claims; nvidia-smi --query-gpu=index,memory.used,memory.free,utilization.gpu --format=csv,noheader; echo "RESUME_END $(date -Iseconds)"
