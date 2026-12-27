"""install_r3.sh (241 06 package, 241 08 package, 139, 133: usage bash -s PLACE), resume_241_r3.sh and arm_241_s08_r3.sh. usage: python -I -B build_install.py"""
import base64, hashlib
from pathlib import Path
V, X = Path("../v2"), Path("../../cl1138_gpu1")
sha = lambda b: hashlib.sha256(b).hexdigest()
new = {n: (V / n).read_bytes() for n in ("zero_share.py", "verify_zero_seg.py")}
old = {"zero_share.py": "a757cb5a6958450a49394d3ed6d107239ba22c929ebe256a7c548758c903ce0a", "verify_zero_seg.py": "a9e6c7abb39ed847c01aa3e8f74ba125529123d0eaedee11da5c2b16249740a4"}
for n in new:
    assert b"\r" not in new[n]
b32 = lambda raw: "\n".join(base64.b32encode(raw).decode()[i:i + 120] for i in range(0, len(base64.b32encode(raw)), 120))
place = lambda n: n.replace(".py", "_v1_%s.py" % old[n][:8])
put = "".join('''base32 -d > %s.r3tmp <<'NEW'
%s
NEW
[ "$(sha256sum < %s.r3tmp | cut -d' ' -f1)" = %s ]
''' % (n, b32(new[n]), n, sha(new[n])) for n in new)
swap = "".join("cp -p %s %s; mv -f %s.r3tmp %s\n" % (n, place(n), n, n) for n in new)
sed = " ".join("-e 's/^%s  %s$/%s  %s\\n%s  %s/'" % (old[n], n, sha(new[n]), n, old[n], place(n)) for n in new)
s = '''set -eu
# CL1172 section 1: the two programs of arms V and R in one package: a difference in R is recorded and no longer stops the run; V or another Top-1 still does. The old files stay under another name
# (copied first, then the new file takes the name in one step, so a queue that waits here never finds the name empty). Starts nothing, no signal, no labels. usage: bash -s 241_06|241_08|139|133
umask 077
X=/home/thsxw/mtr_formal_241/cl1138_gpu1
case "$1" in
  241_06) P=$X/pkg; L=$X/fix_cert32_r2/PACKAGE_SHA256_R2.txt ;;
  241_08) P=$X/s08/pkg; L=$P/PACKAGE_SHA256.txt ;;
  139) P=/mnt/wd/thsxw/thsxw_mtr_womd06_139_zero_20261214/pkg; L=$P/PACKAGE_SHA256_R2.txt ;;
  133) P=/home/thsxw/labdrive_home/mtr_formal/womd_241_20261205/s06_noise_zero_20261214/pkg; L=$P/PACKAGE_SHA256_R2.txt ;;
  *) exit 3 ;;
esac
echo "INSTALL_START $1 $(hostname) $(date -Iseconds)"; cd "$P"
sha256sum -c --quiet --strict "$L"; echo OLD_PACKAGE_OK; for f in PACKAGE_SHA256_R3.txt OLD1 OLD2 zero_share.py.r3tmp verify_zero_seg.py.r3tmp; do [ ! -e "$f" ]; done
if pgrep -u thsxw -f "$P/zero_share.py|$P/verify_zero_seg.py" > /dev/null; then echo "REFUSED in use"; exit 3; fi
PUT''' .replace("OLD1", place("zero_share.py")).replace("OLD2", place("verify_zero_seg.py")).replace("PUT", put) + swap + '''sed SED "$L" > PACKAGE_SHA256_R3.txt
sha256sum -c --quiet --strict PACKAGE_SHA256_R3.txt; diff "$L" PACKAGE_SHA256_R3.txt || true; echo "INSTALL_OK $1 $(sha256sum < PACKAGE_SHA256_R3.txt | cut -d' ' -f1) $(date -Iseconds)"
'''.replace("SED", sed)
Path("install_r3.sh").write_bytes(s.encode())

t = '''set -eu
# CL1172 section 1, on 241 after install_r3.sh 241_06: the zero rows of seed 06 go on on GPU1. STOP_ALL of the claim table (written 11:32 for the limit of check R) gets another name, nothing is deleted.
# usage: bash -s resume        renames STOP_ALL, starts the instance 241g1 again in its own work folder (its row seg_0750_1500 goes on after window 760); the main queue, if it has ended, again too
#        bash -s release_g0    only when the instance 241g0 of GPU0 has ended without computing: its claim "zero 06 0 750" is put aside, so that GPU1 takes the row
umask 077
X=/home/thsxw/mtr_formal_241/cl1138_gpu1; C=$X/run_s06; N=$X/r3_cl1172; echo "RESUME_START $1 $(date -Iseconds)"
cd $X/pkg; sha256sum -c --quiet --strict PACKAGE_SHA256_R3.txt; echo PACKAGE_OK
case "$1" in
resume)
  grep -q '^241g1 .* zero 06 750 1500: __ZERO_CHECK_FAILED .*_R_: ' $C/STOP_ALL; grep -q '_top1_differs_: 0_' $C/STOP_ALL; grep -q 'ZQ_STOP zero 06 750 1500: .*"V": {"actions": [0-9]*, "formal_sha256": "[0-9a-f]*", "pass": true' $X/run_s06_gpu1b/queue.log; echo "STOP_ALL is the limit of check R, V passed, Top-1 the same"; [ ! -e $N ]
  if tmux has-session -t "=mtr06_gpu1b_run" 2>/dev/null || pgrep -u thsxw -f '[z]ero_queue.py 241g1 ' > /dev/null; then echo "REFUSED 241g1 runs"; exit 3; fi
  [ "$(nvidia-smi -i 1 --query-gpu=memory.free --format=csv,noheader,nounits)" -ge 12288 ]
  mkdir $N; cat > $N/run_241_r3.sh <<'Q'
set -u; umask 077
X=/home/thsxw/mtr_formal_241/cl1138_gpu1; cd $X/pkg || exit 3
sha256sum -c --quiet --strict PACKAGE_SHA256_R3.txt || { echo "RUN_REFUSED package digests"; exit 3; }
case "${1:-}" in main) H=241; C=CONFIG_241.json; W=$X/run_s06; T=RUN_241_END ;; gpu1b) H=241g1; C=$X/fix_cert32_r2/CONFIG_241_GPU1B.json; W=$X/run_s06_gpu1b; T=RUN_241_GPU1B_END ;; *) exit 3 ;; esac
/usr/bin/python3 -I -B zero_queue.py $H $C 2>&1 | tee -a "$W/queue.log"
echo "$T rc ${PIPESTATUS[0]} $(date -Iseconds)" | tee -a "$W/queue.log"
Q
  mv -n $C/STOP_ALL $C/STOP_ALL_20261214_R_LIMIT_lifted_by_CL1172; [ ! -e $C/STOP_ALL ]
  tmux new-session -d -s mtr06_gpu1b_run -c $X/pkg "bash $N/run_241_r3.sh gpu1b"; echo "STARTED gpu1b"
  if ! pgrep -u thsxw -f '[z]ero_queue.py 241 ' > /dev/null && grep -q 'ZQ_ROW_DONE order 06' $C/queue.log; then tmux new-session -d -s mtr06_gpu1_run -c $X/pkg "bash $N/run_241_r3.sh main"; echo "STARTED main"; else echo "MAIN still runs, or its order row is not done: left alone"; fi
  sleep 45; tail -n 4 $X/run_s06_gpu1b/queue.log | cut -c1-260; tail -n 2 $C/queue.log | cut -c1-260 ;;
release_g0)
  if pgrep -u thsxw -f '[z]ero_queue.py 241g0 ' > /dev/null; then echo "REFUSED 241g0 is alive"; exit 3; fi
  grep -q '^241g0-1 241g0 ' $C/claims/zero__06__0__750; [ ! -e $X/out/s06_zero/zero/writing_241g0/seg_0000_0750 ]; [ ! -e $X/out/s06_zero/zero/seg_0000_0750 ]
  mkdir -p $C/claims_given_back; mv -n $C/claims/zero__06__0__750 $C/claims_given_back/zero__06__0__750; [ ! -e $C/claims/zero__06__0__750 ]; echo RELEASED ;;
*) exit 3 ;;
esac
ls $C/claims; nvidia-smi --query-gpu=index,memory.used,memory.free,utilization.gpu --format=csv,noheader; echo "RESUME_END $(date -Iseconds)"
'''
Path("resume_241_r3.sh").write_bytes(t.encode())
# seed 08: run_241_s08.sh and arm_241_s08.sh read PACKAGE_SHA256.txt, so the new list takes that name there
lst = (X / "s08_build_01/pkg_241_s08/PACKAGE_SHA256.txt").read_text()
assert sha(lst.encode()) == "0ed171e9acfba9cf93902f12fd58c0aa1a2d9cd8181bd8093404ba81625ef7a6"
out = []
for x in lst.splitlines():
    h, n = x.split("  ")
    out += ["%s  %s" % (sha(new[n]), n), "%s  %s" % (old[n], place(n))] if n in new and h == old[n] else [x]
r3 = "\n".join(out) + "\n"
assert r3.count("_v1_") == 2
Path("S08_PACKAGE_SHA256_R3.txt").write_bytes(r3.encode())
a = (X / "s08_build_01/arm_241_s08.sh").read_text(encoding="utf-8")
line = 'cd "$R/pkg"\n'
assert a.count(line) == 1 and a.count("0ed171e9acfba9cf93902f12fd58c0aa1a2d9cd8181bd8093404ba81625ef7a6") == 1
a = a.replace(line, line + '[ "$(sha256sum < PACKAGE_SHA256_R3.txt | cut -d" " -f1)" = "%s" ]; [ ! -e PACKAGE_SHA256_v1_0ed171e9.txt ]; mv -n PACKAGE_SHA256.txt PACKAGE_SHA256_v1_0ed171e9.txt; cp PACKAGE_SHA256_R3.txt PACKAGE_SHA256.txt   # CL1172: the list with the two new programs\n' % sha(r3.encode()))
a = a.replace("0ed171e9acfba9cf93902f12fd58c0aa1a2d9cd8181bd8093404ba81625ef7a6", sha(r3.encode()))
Path("arm_241_s08_r3.sh").write_bytes(a.encode())
for p in ("install_r3.sh", "resume_241_r3.sh", "arm_241_s08_r3.sh", "S08_PACKAGE_SHA256_R3.txt"):
    print(sha(Path(p).read_bytes()), p)
