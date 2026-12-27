"""usage: python -I -B make_send.py"""
import hashlib
from pathlib import Path
H = Path(__file__).resolve().parent; sh = lambda t: hashlib.sha256(t.encode()).hexdigest()
p = (H.parent / "cl1172_pad/pad_s0.py").read_text(encoding="utf-8"); w = (H / "wait_pad3.py").read_text(encoding="utf-8")
assert sh(p) == "76b0b783c59f5df92de4be2aeafe9d78be42f082bf84f2d8cd8dc062762280ed"
(H / "send_wait3.sh").write_bytes(('''set -eu
# 241, CL1186 section 3: places pad3_s0.py (unchanged) and its waiter, starts the waiter in tmux. No labels, deletes nothing, no signal
umask 077; X=/home/thsxw/mtr_formal_241/cl1138_gpu1; cd $X/pos06; echo "SEND $(date -Iseconds)"; df -B1 --output=avail /home | tail -n 1
[ ! -e pad3 ]; [ ! -e pad3_s0.py ]; [ ! -e wait_pad3.py ]
cat > pad3_s0.py <<'PY'
%sPY
cat > wait_pad3.py <<'PY'
%sPY
[ "$(sha256sum < pad3_s0.py | cut -d' ' -f1)" = %s ]; [ "$(sha256sum < wait_pad3.py | cut -d' ' -f1)" = %s ]; echo DIGESTS_OK
tmux new-session -d -s mtr06_pad3 -c $X/pos06 "/usr/bin/python3 -I -B wait_pad3.py $X 2>&1 | tee pad3_job.log"
sleep 8; cat pad3_job.log; tmux ls | grep mtr06; echo "SEND_END $(date -Iseconds)"
''' % (p, w, sh(p), sh(w))).encode())
print(sh(w), "wait_pad3.py"); print(hashlib.sha256((H / "send_wait3.sh").read_bytes()).hexdigest(), "send_wait3.sh")
