"""usage: python -I -B make_send.py"""
import hashlib
from pathlib import Path
w = Path("waiters_241.py").read_bytes(); assert b"\r" not in w and b"\nPYEND" not in w; sha = hashlib.sha256(w).hexdigest()
t = '''set -eu
# 241, CL1190: ends my old waiter of the measurement (tmux mtr06_pad3; it only waits, nothing of it was started), places waiters_241.py and starts its three uses in tmux. No labels, deletes nothing, touches no other process
umask 077; X=/home/thsxw/mtr_formal_241/cl1138_gpu1; cd $X/pos06; echo "SEND $(date -Iseconds)"
[ ! -e waiters_241.py ]; [ ! -e zero_g0.log ]; [ ! -e release_g1.log ]; [ ! -e pad4_job.log ]; [ ! -e pad3 ]; [ ! -e pad4 ]; tail -n 1 pad3_job.log | grep -q ' W3_WAIT '; [ -f $X/fix_cert32_r2/CONFIG_241_GPU0.json ]; (cd $X/pkg; sha256sum -c --quiet --strict PACKAGE_SHA256_R4.txt); echo CHECKS_OK
echo "MULTI $(pgrep -u thsxw -af 'cl1005_multiobj/[w]omd' | wc -l)"; ls -l $X/run_s06_gpu0/HOLD $X/run_s06_gpu1b/HOLD; tail -n 1 $X/run_s06_gpu0/queue.log; tail -n 2 $X/run_s06_gpu1b/queue.log | cut -c1-200; ls $X/run_s06/claims | tr '\\n' ' '; echo
cat > waiters_241.py <<'PYEND'
%sPYEND
[ "$(sha256sum < waiters_241.py | cut -d' ' -f1)" = %s ]; echo DIGEST_OK
tmux kill-session -t =mtr06_pad3; sleep 2; if pgrep -u thsxw -f 'wait_[p]ad3.py' > /dev/null; then echo "REFUSED the old waiter is alive"; exit 3; fi; [ ! -e pad3 ]; echo "$(date -Iseconds) W3_ENDED by CL1190, replaced by waiters_241.py pad" >> pad3_job.log; echo OLD_WAITER_ENDED
for u in "zero mtr06_wait_g0 zero_g0.log" "release mtr06_wait_g1 release_g1.log" "pad mtr06_wait_pad pad4_job.log"; do set -- $u; tmux new-session -d -s $2 -c $X/pos06 "/usr/bin/python3 -I -B waiters_241.py $1 $X 2>&1 | tee $3"; done
sleep 8; tail -n 3 zero_g0.log release_g1.log pad4_job.log; tmux ls | grep mtr06; echo "SEND_END $(date -Iseconds)"
''' % (w.decode("utf-8"), sha)
Path("send_waiters.sh").write_bytes(t.encode()); print(sha, "waiters_241.py"); print(hashlib.sha256(t.encode()).hexdigest(), "send_waiters.sh")
