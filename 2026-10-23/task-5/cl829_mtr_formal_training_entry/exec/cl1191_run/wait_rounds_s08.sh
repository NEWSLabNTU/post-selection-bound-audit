# CL1191 section 2 point 3, in tmux on 241: the waiter of seed 08 for 8 h a round, three rounds at most; only exit 5 (limit reached, nothing was started) brings another round
for n in 1 2 3; do echo "$(date +%Y-%m-%dT%H:%M:%S%z) W_ROUND $n of 3"; /usr/bin/python3 -I -B /home/thsxw/mtr_formal_241/cl1138_gpu1/s08_wait_r2/wait_241_s08_r2.py; rc=$?; [ $rc = 5 ] || break; done
echo "$(date +%Y-%m-%dT%H:%M:%S%z) W_ROUNDS_END round $n rc $rc"
