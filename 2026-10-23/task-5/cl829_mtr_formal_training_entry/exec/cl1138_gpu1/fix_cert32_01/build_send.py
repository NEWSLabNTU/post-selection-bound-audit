"""Writes send_241_r2.sh: installs the new cert_check.py on 241 beside the old one and starts the two queues of seed 06 in tmux. usage: python -I -B build_send.py (send_241_r2.sh must not exist)"""
import base64, hashlib, io, tarfile
from pathlib import Path
sha = lambda b: hashlib.sha256(b).hexdigest()
old = Path("../build_03/pkg_241/PACKAGE_SHA256.txt").read_bytes()
new = Path("cert_check.py").read_bytes()
v1 = sha(Path("cert_check_v1.py").read_bytes())
assert old.count(v1.encode()) == 1 and v1.startswith("099ad915") and sha(new).startswith("a44ebe58")
r2 = old.replace(("%s  cert_check.py\n" % v1).encode(), ("%s  cert_check.py\n%s  cert_check_v1_099ad915.py\n" % (sha(new), v1)).encode())
assert r2.count(b"\n") == old.count(b"\n") + 1
Path("PACKAGE_SHA256_R2.txt").write_bytes(r2)
put = {"cert_check.py": new, "PACKAGE_SHA256_R2.txt": r2, "run_241_r2.sh": Path("run_241_r2.sh").read_bytes()}
assert not any(b"\r" in x for x in put.values())
buf = io.BytesIO()
with tarfile.open(fileobj=buf, mode="w:xz") as t:
    for n, raw in sorted(put.items()):
        i = tarfile.TarInfo(n); i.size = len(raw); i.mode = 0o600
        t.addfile(i, io.BytesIO(raw))
b = base64.b32encode(buf.getvalue()).decode()
pkg = "\n".join(b[i:i + 120] for i in range(0, len(b), 120))
text = '''set -eu
# CL1166 section 2 items 1 and 3, on 241. The old cert_check.py is renamed, nothing is deleted. Starts the two tmux sessions once; refuses when anything is not as read at 11:11.
umask 077
R=/home/thsxw/mtr_formal_241/cl1138_gpu1; F=$R/fix_cert32_r2; PAT='cl1005_multiobj/[w]omd'
echo "SEND_START $(date -Iseconds)"
[ "$(tail -n 1 $R/run_s06/queue.log)" = "RUN_241_END rc 4 2026-12-14T07:21:30+08:00" ]; [ ! -e $F ]; [ ! -e $R/run_s06_gpu0 ]; [ -s $R/out/s06_order/ledger/ORDER_VERIFIED.json ]; [ -z "$(ls -A $R/out/s06_ordercert)" ]
for s in mtr06_gpu1_run mtr06_gpu0_run mtr08_gpu1_wait; do if tmux has-session -t "=$s" 2>/dev/null; then echo "REFUSED session $s"; exit 3; fi; done
sha256sum $R/out/s06_order/ledger/LEDGER.jsonl $R/out/s06_order/ledger/ORDER_VERIFIED.json
cd $R/pkg; sha256sum -c --quiet --strict PACKAGE_SHA256.txt; echo OLD_PACKAGE_OK
mkdir $F; cd $F; base32 -d <<'PKG' | tar -xJf -
@PKG@
PKG
[ "$(sha256sum < cert_check.py | cut -d' ' -f1)" = @NEW@ ]; [ "$(sha256sum < run_241_r2.sh | cut -d' ' -f1)" = @RUN@ ]
mv -n $R/pkg/cert_check.py $R/pkg/cert_check_v1_099ad915.py; [ ! -e $R/pkg/cert_check.py ]; cp cert_check.py $R/pkg/cert_check.py
cd $R/pkg; sha256sum -c --quiet --strict $F/PACKAGE_SHA256_R2.txt; echo NEW_PACKAGE_OK
G0=$(nvidia-smi -i 0 --query-gpu=uuid --format=csv,noheader); mkdir $R/run_s06_gpu0
/usr/bin/python3 -I -B - "$G0" <<'P'
import json, sys
R = "/home/thsxw/mtr_formal_241/cl1138_gpu1"
c = json.load(open(R + "/pkg/CONFIG_241.json"))
assert sys.argv[1].startswith("GPU-") and sys.argv[1] != c["gpu_uuid"]
c.update(gpu_uuid=sys.argv[1], work=R + "/run_s06_gpu0", dense_pattern="cl1005_multiobj/[w]omd")
json.dump(c, open(R + "/fix_cert32_r2/CONFIG_241_GPU0.json", "x"), indent=1, sort_keys=True)
P
sha256sum $F/CONFIG_241_GPU0.json
tmux new-session -d -s mtr06_gpu1_run -c $R/pkg "bash $F/run_241_r2.sh gpu1"; echo "STARTED gpu1 $(date -Iseconds)"
echo "MULTIOBJECT_PROCESSES $(pgrep -u thsxw -f "$PAT" | wc -l)"; pgrep -u thsxw -af "$PAT" | cut -c1-160 || true
if [ "$(nvidia-smi -i 0 --query-gpu=memory.free --format=csv,noheader,nounits)" -ge 12288 ]; then tmux new-session -d -s mtr06_gpu0_run -c $R/pkg "bash $F/run_241_r2.sh gpu0"; echo "STARTED gpu0 $(date -Iseconds)"; else echo "GPU0 has too little free memory, not started"; fi
for i in $(seq 1 25); do [ -s $R/run_s06_gpu0/queue.log ] && break; sleep 1; done; sleep 12; tail -n 5 $R/run_s06/queue.log | cut -c1-300; echo; cat $R/run_s06_gpu0/queue.log | cut -c1-300
tmux ls | grep mtr; nvidia-smi --query-gpu=index,memory.used,memory.free,utilization.gpu --format=csv,noheader; echo "SEND_END $(date -Iseconds)"
'''
text = text.replace("@PKG@", pkg).replace("@NEW@", sha(new)).replace("@RUN@", sha(put["run_241_r2.sh"]))
with open("send_241_r2.sh", "xb") as f: f.write(text.encode())
for n in ("cert_check.py", "run_241_r2.sh", "PACKAGE_SHA256_R2.txt", "send_241_r2.sh"): print(sha(Path(n).read_bytes()), n)
