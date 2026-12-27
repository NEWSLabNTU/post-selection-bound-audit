"""usage: python -I -B make_send_pad.py"""
import hashlib
from pathlib import Path
b = Path("waiters_241_r2.py").read_bytes(); assert b"\r" not in b and b"\nPYEND" not in b; sha = hashlib.sha256(b).hexdigest()
t = '''set -eu
# 241, CL1191 section 1: places waiters_241_r2.py and starts its use "pad" in tmux. The old waiter of the measurement (mtr06_pad3) stays as it is. No labels, deletes nothing
umask 077; X=/home/thsxw/mtr_formal_241/cl1138_gpu1; cd $X/pos06; echo "SEND $(date -Iseconds)"; [ ! -e waiters_241_r2.py ]; [ ! -e pad_r2_job.log ]; [ ! -e pad3 ]; echo CHECKS_OK
cat > waiters_241_r2.py <<'PYEND'
%sPYEND
[ "$(sha256sum < waiters_241_r2.py | cut -d' ' -f1)" = %s ]; echo DIGEST_OK
tmux new-session -d -s mtr06_wait_pad -c $X/pos06 "/usr/bin/python3 -I -B waiters_241_r2.py pad $X 2>&1 | tee pad_r2_job.log"
sleep 5; tail -n 3 pad_r2_job.log pad3_job.log zero_g0.log release_g1.log; tmux ls | grep mtr; echo "SEND_END $(date -Iseconds)"
''' % (b.decode("utf-8"), sha)
Path("send_pad.sh").write_bytes(t.encode()); print(hashlib.sha256(t.encode()).hexdigest(), "send_pad.sh")
