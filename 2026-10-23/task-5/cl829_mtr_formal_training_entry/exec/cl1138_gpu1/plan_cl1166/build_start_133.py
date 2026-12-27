"""Writes start_keep_133.sh: places the approved keep_share_133.sh (CL1172 section 2, by digest) on 133 and starts it once, in tmux. usage: python -I -B build_start_133.py"""
import base64, hashlib
from pathlib import Path
raw = Path("keep_share_133.sh").read_bytes(); sha = hashlib.sha256(raw).hexdigest()
assert sha == "9648cd5c9c885517766cb61f0fb5cc8d25943dadd6ade12e45e252df58dc12e0" and b"\r" not in raw
b = base64.b32encode(raw).decode(); b = "\n".join(b[i:i + 120] for i in range(0, len(b), 120))
t = '''set -eu
# CL1172 section 2 on 133: the approved keep_share_133.sh, no environment variable of its own set, its output on the terminal and in keep_share_133.log. Deletes nothing, no signal.
umask 077; P=/var/tmp/thsxw_mtr_womd_share_pkg_20261212; cd $P; echo "START $(date -Iseconds) $(hostname)"; tail -n 1 queue.log
[ ! -e keep_share_133.sh ]; [ ! -e keep_share_133.log ]; if tmux has-session -t "=cl1172_keep133" 2>/dev/null; then echo REFUSED; exit 3; fi
base32 -d > keep_share_133.sh <<'KEEP'
%s
KEEP
[ "$(sha256sum < keep_share_133.sh | cut -d' ' -f1)" = %s ]; echo DIGEST_OK
nvidia-smi --query-gpu=memory.used,memory.free,utilization.gpu --format=csv,noheader; df -B1 --output=avail,target / | tail -n 1; timeout 20 df -B1 --output=avail,target /home/thsxw/labdrive_home | tail -n 1
tmux new-session -d -s cl1172_keep133 -c $P "env -u KEEP_P -u KEEP_PAUSE -u KEEP_SHA bash keep_share_133.sh 2>&1 | tee keep_share_133.log"
sleep 40; cat keep_share_133.log; tail -n 6 queue.log | cut -c1-260; pgrep -u thsxw -af '[s]hare_queue_r1.sh 133|[k]eep_share_133.sh'; echo "START_END $(date -Iseconds)"
''' % (b, sha)
with open("start_keep_133.sh", "xb") as f: f.write(t.encode())
print(hashlib.sha256(t.encode()).hexdigest(), "start_keep_133.sh")
