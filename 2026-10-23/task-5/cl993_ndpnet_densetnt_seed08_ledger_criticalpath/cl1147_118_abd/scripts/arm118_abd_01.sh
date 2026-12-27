nvidia-smi --query-gpu=index,uuid,memory.used,utilization.gpu --format=csv,noheader
# CL1147 on 118: start the waiter in its own tmux session. ONLY AFTER the coordinator approved these digests.
set -eu
J=/home/thsxw/cl1147_118_abd
cd /home/thsxw/cl1147_118_abd
sha256sum -c --quiet <<'SUMS'
fb3fd819611187fc0ecf43cd77216016a7e8e7fcc58ba55ebbaba6a7b65d7c3f  code/check_n1zero.py
749aa52bdd8fab6af9c05d32cbfb3bcb5cea644e4c334a35e3ba4f860174acb1  code/check_zero_arms_r2.py
13adcdef775c748138f2319d6925a5848891b7bd8b749934b4ec06a87b5fd864  code/compare_repeat.py
e5687402c1969de35d7eea5a1e312ae531c88c3680e4cf9eba5bdadea4145a18  code/dryrun_abd.py
35463c87c4ca7d8993126ed76e1500b730dae0033170141a097d574f1ac98fee  code/expected.json
6f2616199a15adc398b915ad08a0b761caa61028647e6ed4ce32ca93af4e25e6  code/job.sh
b0364fad81ce9bbd583f92cdbfef07aebac874859c0e074f7c3ee6314266d461  code/n0_ledger_r4.py
8a08b94fbebb640dc1b18a07049f1259a238f0650bbefcf70fd767687190684e  code/run_audited.py
1054346bcaabf4e3b93d93358a26f10daa8661d513da249751ca9b9fe7fac522  code/speed_d.py
cfe259241a7887b6b3c17415b8008ac4b6a4c4e27e1686aa189040c6b1a66f83  code/summary.py
7893bade29014172a17a047e60542c35afb38e3b46c8dd7ea0c2cd6afa98e638  code/waiter.sh
821565376b0b6e5cbd3a01a9bc242455a0a65cf56f333a3f03e37c889e57db89  lists/b_0.txt
d221cf3beb1c501366f5794a9533cd798f04c878ef984a5a19856b4bb20c8795  lists/b_1.txt
72d9ec59d86a8c17eb1c9bdbb9e3fe487aac246a2ea462dd49075e28cd7350c2  lists/b_2.txt
55d08c4fd4d9ca48da39ef4bbc3fedd000759248e522f6e65d832bdd9db93e80  lists/b_3.txt
b100706101f97e92a54cf97b944b2b0822c8255c89d553db5c7984fe11d95a17  lists/b_4.txt
24e8b772cc74397805ef7687a23bb4021919d72d5c170d4f19aa1648e2c066c2  lists/first_hour_windows.txt
b3bb197a6c67f242b85cb6811c4bea8fa09a62f444e0bfdd2667b50357345c69  lists/smoke_windows.txt
SUMS
echo "DIGESTS_OK 18 files"
if tmux has-session -t "=cl1147_abd" 2>/dev/null; then echo "REFUSED: session cl1147_abd exists"; exit 1; fi
if test -e "$J/STARTED" || test -e "$J/job.log"; then echo "REFUSED: this batch was armed before"; exit 1; fi
echo "START $(date -Is)"
tmux new-session -d -s cl1147_abd "bash $J/code/waiter.sh >> $J/job.log 2>&1"
sleep 10
tmux ls; tmux list-panes -t "=cl1147_abd:" -F 'pane pid #{pane_pid}'; cat "$J/job.log"
echo "END $(date -Is)"
