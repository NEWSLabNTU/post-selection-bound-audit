"""usage: python -I -B make_send_two.py      the two waiters that do not concern the measurement; the old waiter of the measurement is left as it is"""
import hashlib
from pathlib import Path
w = Path("waiters_241.py").read_bytes(); assert b"\r" not in w and b"\nPYEND" not in w; sha = hashlib.sha256(w).hexdigest()
t = '''set -eu
# 241, CL1190 sections 1 and 2: places waiters_241.py and starts its uses "zero" and "release" in tmux. The waiter of the measurement (mtr06_pad3) is not touched. No labels, deletes nothing
umask 077; X=/home/thsxw/mtr_formal_241/cl1138_gpu1; cd $X/pos06; echo "SEND $(date -Iseconds)"
[ ! -e waiters_241.py ]; [ ! -e zero_g0.log ]; [ ! -e release_g1.log ]; [ -f $X/fix_cert32_r2/CONFIG_241_GPU0.json ]; (cd $X/pkg; sha256sum -c --quiet --strict PACKAGE_SHA256_R4.txt); echo CHECKS_OK
echo "MULTI $(pgrep -u thsxw -af 'cl1005_multiobj/[w]omd' | wc -l)"; ls -l $X/run_s06_gpu0/HOLD $X/run_s06_gpu1b/HOLD; tail -n 1 $X/run_s06_gpu0/queue.log; tail -n 2 $X/run_s06_gpu1b/queue.log | cut -c1-200; ls $X/run_s06/claims | tr '\\n' ' '; echo
cat > waiters_241.py <<'PYEND'
%sPYEND
[ "$(sha256sum < waiters_241.py | cut -d' ' -f1)" = %s ]; echo DIGEST_OK
for u in "zero mtr06_wait_g0 zero_g0.log" "release mtr06_wait_g1 release_g1.log"; do set -- $u; tmux new-session -d -s $2 -c $X/pos06 "/usr/bin/python3 -I -B waiters_241.py $1 $X 2>&1 | tee $3"; done
sleep 8; tail -n 3 zero_g0.log release_g1.log pad3_job.log; tmux ls | grep mtr06; echo "SEND_END $(date -Iseconds)"
''' % (w.decode("utf-8"), sha)
Path("send_two.sh").write_bytes(t.encode()); print(sha, "waiters_241.py"); print(hashlib.sha256(t.encode()).hexdigest(), "send_two.sh")
