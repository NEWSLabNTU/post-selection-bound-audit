"""send_s0.sh: places pad_s0.py and a launcher on 241 and starts them in tmux, only when neither the certificate twin nor the eight rows run. usage: python -I -B make_send_s0.py"""
import hashlib
from pathlib import Path
E = Path(__file__).resolve().parent.parent
sh = lambda t: hashlib.sha256(t.encode()).hexdigest()
p = (E / "cl1172_pad/pad_s0.py").read_text(encoding="utf-8")
L = (E / "cl1172_pos06/launch_pad_gpu1.py").read_text(encoding="utf-8")
L = L.replace('"pad/PAD.txt"', '"pad3/S0.txt"').replace('"pad/pad.log"', '"pad3/pad.log"').replace('"pad"', '"pad3"').replace('"pad_tail.py"', '"pad3_s0.py"').replace("Runs pad_tail.py", "Runs pad3_s0.py")
L = L.replace(", on GPU1 beside the certificate twin (card 0 is in use by the multi-object WOMD run); the folder pad is then taken, so run_gpu0.sh does not measure again", ", on GPU1 after the certificate twin")
L = L.replace("launch_pad_gpu1.py FOLDER", "launch_pad3.py FOLDER")
assert L.count("pad3") >= 6 and '"pad"' not in L
(E / "cl1182_run/send_s0.sh").write_bytes(('''set -eu
# 241, CL1182 section 3: the measurement on the 307 windows, on GPU1, own folder pad3, no labels, deletes nothing, no signal
umask 077; X=/home/thsxw/mtr_formal_241/cl1138_gpu1; cd $X/pos06; echo "SEND $(date -Iseconds)"
if pgrep -u thsxw -f '[o]rder_ledger.py|[p]os_queue.py|[n]oise_share.py|[z]ero_share.py' > /dev/null; then echo "REFUSED the twin, the eight rows or a zero row still runs"; exit 3; fi
[ ! -e pad3 ]; [ ! -e pad3_s0.py ]
cat > pad3_s0.py <<'PY'
%sPY
cat > launch_pad3.py <<'PY'
%sPY
[ "$(sha256sum < pad3_s0.py | cut -d' ' -f1)" = %s ]; [ "$(sha256sum < launch_pad3.py | cut -d' ' -f1)" = %s ]; echo DIGESTS_OK
tmux new-session -d -s mtr06_pad3 -c $X/pos06 "/usr/bin/python3 -I -B launch_pad3.py $X/pos06 2>&1 | tee pad3_job.log"
sleep 60; cat pad3_job.log; tail -n 2 pad3/pad.log | cut -c1-200; wc -l pad3/S0.txt; echo "SEND_END $(date -Iseconds)"
''' % (p, L, sh(p), sh(L))).encode())
print(sh(L), "launch_pad3.py"); print(hashlib.sha256((E / "cl1182_run/send_s0.sh").read_bytes()).hexdigest(), "send_s0.sh")
