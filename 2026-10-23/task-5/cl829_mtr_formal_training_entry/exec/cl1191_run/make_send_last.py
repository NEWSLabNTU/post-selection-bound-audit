"""usage: python -I -B make_send_last.py"""
import hashlib
from pathlib import Path
b = Path("last_row_241.py").read_bytes(); assert b"\r" not in b and b"\nPYEND" not in b; sha = hashlib.sha256(b).hexdigest()
t = '''set -eu
# 241, CL1190 section 2: places last_row_241.py and starts it in tmux; it only looks until the row given back has been left over. No labels, deletes nothing
umask 077; X=/home/thsxw/mtr_formal_241/cl1138_gpu1; cd $X/pos06; echo "SEND $(date -Iseconds)"; [ ! -e last_row_241.py ]; [ ! -e last_row.log ]; [ "$(sha256sum < waiters_241_r2.py | cut -d' ' -f1)" = dab2b64ebfa10c0a94f5d418662e94b87bde1fa8223b999278e736bfeaa8a81c ]
cat > last_row_241.py <<'PYEND'
%sPYEND
[ "$(sha256sum < last_row_241.py | cut -d' ' -f1)" = %s ]; echo DIGEST_OK
tmux new-session -d -s mtr06_last_row -c $X/pos06 "/usr/bin/python3 -I -B last_row_241.py $X 2>&1 | tee last_row.log"
sleep 5; cat last_row.log; tail -n 1 zero_g0.log; tail -n 1 $X/run_s06_gpu0/queue.log | cut -c1-200; tmux ls | grep mtr; echo "SEND_END $(date -Iseconds)"
''' % (b.decode("utf-8"), sha)
Path("send_last.sh").write_bytes(t.encode()); print(sha, "last_row_241.py"); print(hashlib.sha256(t.encode()).hexdigest(), "send_last.sh")
