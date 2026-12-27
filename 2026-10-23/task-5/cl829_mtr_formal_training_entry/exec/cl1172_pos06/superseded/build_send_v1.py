"""Package for the check of card 0 of 241 and its carrier send_check_241.sh. usage: python -I -B build_send.py"""
import base64, hashlib, io, json, lzma, tarfile
from pathlib import Path
E, B = Path(".."), Path("build_01/pos06")
OLD = E / "cl1138_gpu1/build_03/pkg_241"
G = E / "mtr_133_gap_20261211"
X = "/home/thsxw/mtr_formal_241/cl1138_gpu1"
(B / "pkg").mkdir(parents=True); (B / "reserve").mkdir()
files = {"pkg/zero_queue.py": OLD / "zero_queue.py", "pkg/zero32.py": OLD / "zero32.py", "pkg/host_check.py": OLD / "host_check.py", "pkg/noise_share.py": OLD / "noise_share.py", "pkg/verify_curve_seg.py": G / "curves_s28/verify_curve_seg.py",
         "pkg/pos_queue.py": Path("pos_queue.py"), "pad_tail.py": E / "cl1172_pad/pad_tail.py", "launch_pad.py": Path("launch_pad.py"), "run_gpu0.sh": Path("run_gpu0.sh"), "reserve/reserve_06.py": Path("reserve_06.py"),
         "reserve/claim_r1.sh": G / "share_s34/claim_r1.sh", "reserve/SHARE_TABLE.txt": G / "share_s34/SHARE_TABLE.txt", "reserve/rehearse_reserve_241.sh": Path("rehearse_reserve_241.sh")}
for n, p in files.items():
    raw = p.read_bytes(); assert b"\r" not in raw, n
    (B / n).write_bytes(raw)
c = {"home": X + "/pos06/pkg", "work": X + "/pos06/run", "out_root": X, "out": {"06": X + "/out/s06_curves"}, "runtime": {"06": X + "/rt06"}, "gpu_uuid": "GPU-0b2c709a-5d79-56b4-b644-14f02a3cc18f", "user": "thsxw",
     "dense_pattern": "cl1005_multiobj/[w]omd", "floor_bytes": 250000000000, "need_order": 8000000000, "need_row": 16000000000, "card_wait_max_s": 21600, "sample_s": 60,
     "repro": {"folder": "/home/thsxw/labdrive_home/mtr_formal/womd_241_20261205/s06_noise_curves_20261212/amp1_0p3m/seg_0000_0750", "set": "amp1_0p3m", "hi": 60}}
(B / "pkg/CONFIG_POS06.json").write_bytes((json.dumps(c, indent=1, sort_keys=True) + "\n").encode())
names = sorted(p.relative_to(B).as_posix() for p in B.rglob("*") if p.is_file())
(B / "PACKAGE_SHA256.txt").write_bytes("".join("%s  %s\n" % (hashlib.sha256((B / n).read_bytes()).hexdigest(), n) for n in names).encode())
buf = io.BytesIO()
with tarfile.open(fileobj=buf, mode="w", format=tarfile.USTAR_FORMAT) as t:
    for n in names + ["PACKAGE_SHA256.txt"]:
        raw = (B / n).read_bytes(); i = tarfile.TarInfo(n); i.size, i.mode = len(raw), 0o600; t.addfile(i, io.BytesIO(raw))
b = base64.b32encode(lzma.compress(buf.getvalue(), preset=9)).decode(); b = "\n".join(b[i:i + 120] for i in range(0, len(b), 120))
s = '''set -eu
# 241: package for card 0 (CL1172 section 3, check before the first row) and the measurement of section 1 item 5; new folder, deletes nothing, no signal, no labels
umask 077; X=%s; [ ! -e $X/pos06 ]; mkdir $X/pos06 $X/pos06/run; mkdir -p $X/out/s06_curves; cd $X/pos06
base32 -d <<'PKG' | tar -xJf -
%s
PKG
sha256sum -c --quiet PACKAGE_SHA256.txt; echo "PACKAGE_OK $(sha256sum < PACKAGE_SHA256.txt | cut -c1-64) $(date -Iseconds)"
nvidia-smi --query-gpu=index,memory.used,memory.free,utilization.gpu --format=csv,noheader
tmux new-session -d -s mtr06_pos_check -c $X/pos06 "bash run_gpu0.sh 2>&1 | tee job.log"
timeout 60 bash reserve/rehearse_reserve_241.sh $X/pos06/reserve 2>&1 | cut -c1-600
sleep 5; cat job.log | cut -c1-300; echo "SEND_END $(date -Iseconds)"
''' % (X, b)
Path("send_check_241.sh").write_bytes(s.encode())
print(hashlib.sha256(s.encode()).hexdigest(), "send_check_241.sh", len(s)); print((B / "PACKAGE_SHA256.txt").read_text())
