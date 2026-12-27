"""On the PC: the package of seed 08 for 241 (CL1154 section 2) and the scripts that would send, prepare and arm it. Sends nothing.
usage: python -I -B build_s08.py OUT_DIR (must not exist)     -> pkg_241_s08 with PACKAGE_SHA256.txt, MOVE_CONF.json, send_1_package.sh, send_3_prepare.sh, arm_241_s08.sh, BUILD.txt"""
import base64
import hashlib
import io
import json
import sys
import tarfile
from pathlib import Path

H = Path(__file__).resolve().parent
X, E, O = H.parent, H.parent.parent, Path(sys.argv[1])
P06, G = X / "build_03/pkg_241", E / "mtr_133_gap_20261211"
sha = lambda raw: hashlib.sha256(raw).hexdigest()
R, TOKEN, LIMIT = "/home/thsxw/mtr_formal_241/cl1138_gpu1/s08", "241-s08-1", 10_800
HOME139 = "/mnt/wd/thsxw/thsxw_mtr_womd06_139_zero_20261214/pkg"
rows = [r for r in (X / "build_03/pkg_139/TABLE.txt").read_text().splitlines() if r.startswith("zero 08 ")]
table_sha = sha((X / "build_03/pkg_139/TABLE.txt").read_bytes())
assert len(rows) == 8 and table_sha.startswith("5f19ae06")
c = json.loads((P06 / "CONFIG_241.json").read_bytes())
for k in ("main_cert", "ordercert", "ref_cert"):
    del c[k]
c.update(home=R + "/pkg", work=R + "/run_s08", claim_cmd=["/usr/bin/python3", "-I", "-B", R + "/run_s08/claim_row.py"], runtime={"08": R + "/rt08"}, order={"08": R + "/out/s08_check"}, zero={"08": R + "/out/s08_zero"},
         move_seed="08", move_rows=rows, rows_file=R + "/ROWS_S08.json", rows_limit_s=LIMIT, table_sha="written by s08_run.py from the rows it received")
put = {"CONFIG_241_S08.json": (json.dumps(c, indent=1, sort_keys=True) + "\n").encode(), "formal_LEDGER_s08.jsonl": (X / "build_03/pkg_139/formal_LEDGER_s08.jsonl").read_bytes()}
assert sha(put["formal_LEDGER_s08.jsonl"]) == "0b0e27f8b08bf43f06bf2454e92543837f11107c61e364daa22d8deda2272e55"
same = ("zero_queue.py", "claim_row.py", "zero_share.py", "verify_zero_seg.py", "zero32.py", "host_check.py", "noise_share.py", "cert_check.py", "order_ledger.py", "preflight.py")   # the approved bytes of seed 06's package
approved = dict(reversed(x.split("  ", 1)) for x in (P06 / "PACKAGE_SHA256.txt").read_text().splitlines())
for n in same:
    put[n] = (P06 / n).read_bytes()
    assert sha(put[n]) == approved[n], n
for n in ("s08_run.py", "wait_241_s08.py", "run_241_s08.sh", "prepare_tree_s08.py", "preflight_241_s08.sh", "rehearse_wait_s08.py"):
    put[n] = (H / n).read_bytes()
for p in (G / "curves_s28/noise_curve.py", G / "reg_s35/noise_reg.py", G / "reg_s35/zero_reg.py", G / "curves_s28/zero_n2_s08.py", G / "share_s34/noise_share.py"):
    put["tools08/" + p.name] = p.read_bytes()
    assert p.name == "zero_n2_s08.py" or sha(put["tools08/" + p.name]) == approved["tools06/" + p.name]
assert not any(b"\r" in x for x in put.values()), [n for n, x in put.items() if b"\r" in x]
listing = "".join("%s  %s\n" % (sha(raw), n) for n, raw in sorted(put.items())).encode()
(O / "pkg_241_s08/tools08").mkdir(parents=True)
buf = io.BytesIO()
with tarfile.open(fileobj=buf, mode="w:xz") as t:
    for n, raw in sorted(list(put.items()) + [("PACKAGE_SHA256.txt", listing)]):
        (O / "pkg_241_s08" / n).write_bytes(raw)
        i = tarfile.TarInfo(n)
        i.size, i.mode = len(raw), 0o600
        t.addfile(i, io.BytesIO(raw))
b32 = base64.b32encode(buf.getvalue()).decode()
L = sha(listing)
put_script = lambda n, text: (O / n).write_bytes(text.encode())
put_script("send_1_package.sh", """set -eu
# CL1154 section 2, on 241: new folder cl1138_gpu1/s08 with the package of seed 08. Starts nothing.
umask 077
R=%s; [ "$(df -B1 --output=avail /home/thsxw/mtr_formal_241 | tail -n 1 | tr -d ' ')" -ge 400000000000 ]; mkdir "$R" "$R/pkg" "$R/ref_formal" "$R/ref_formal/w"; cd "$R/pkg"; base32 -d <<'PKG' | tar -xJf -
%sPKG
[ "$(sha256sum < PACKAGE_SHA256.txt | cut -d' ' -f1)" = "%s" ]; sha256sum -c --quiet --strict PACKAGE_SHA256.txt; echo "PACKAGE_OK $(date -Iseconds)"
""" % (R, "".join(b32[k:k + 76] + "\n" for k in range(0, len(b32), 76)), L))
put_script("send_3_prepare.sh", """set -eu
# CL1154 section 2, on 241, after the 32 formal shards of seed 08 arrived (send_2_*.sh): one detached CPU job at nice 19: rehearsal of the waiter with a stand-in program, links
# and digests of seed 08 (prepare_tree_s08.py), CPU preflight of the model. Uses no card memory, arms nothing, writes only below cl1138_gpu1/s08.
umask 077
R=%s; cd "$R/pkg"; [ "$(sha256sum < PACKAGE_SHA256.txt | cut -d' ' -f1)" = "%s" ]; sha256sum -c --quiet --strict PACKAGE_SHA256.txt; [ ! -e "$R/prepare_job.log" ]; [ ! -e "$R/rt08" ]
cat > "$R/prepare_job.sh" <<'JOB'
R=%s; cd "$R/pkg"; echo "JOB_START $(date -Iseconds)"
/usr/bin/python3 -I -B rehearse_wait_s08.py "$R/rehearsal_01" real; echo "REHEARSAL_RC $? $(date -Iseconds)"
/usr/bin/python3 -I -B prepare_tree_s08.py "$R"; echo "TREE_RC $? $(date -Iseconds)"
bash preflight_241_s08.sh; echo "JOB_DONE $(date -Iseconds)"
JOB
nohup setsid nice -n 19 ionice -c 3 bash "$R/prepare_job.sh" > "$R/prepare_job.log" 2>&1 < /dev/null &
echo "PREPARE_SENT $(date -Iseconds)"
""" % (R, L, R))
put_script("arm_241_s08.sh", """set -eu
# CL1154 section 2: hangs wait_241_s08.py into tmux on 241. ONLY after 科研（8） approved the package list by digest. Starts no forward pass itself.
umask 077
R=%s; echo "ARM_START $(date -Iseconds)"; cd "$R/pkg"
[ "$(sha256sum < PACKAGE_SHA256.txt | cut -d' ' -f1)" = "%s" ]; sha256sum -c --quiet --strict PACKAGE_SHA256.txt; echo PACKAGE_OK
grep -q '^PREFLIGHT_OK seed 20261008' "$R/preflight.log"; grep -q '^TREE_RC 0 ' "$R/prepare_job.log"; [ ! -e "$R/run_s08" ]; [ ! -e "$R/out" ]; [ ! -e "$R/wait.log" ]; [ ! -e "$R/ROWS_S08.json" ]
! tmux has-session -t "=mtr08_gpu1_wait" 2>/dev/null
tmux new-session -d -s mtr08_gpu1_wait -c "$R/pkg" "/usr/bin/python3 -I -B wait_241_s08.py 2>&1 | tee $R/wait.log"
for i in $(seq 1 20); do [ -s "$R/wait.log" ] && break; sleep 1; done; sleep 3; cat "$R/wait.log"
p=$(sed -n 's/.* W_ARMED pid \\([0-9]*\\) .*/\\1/p' "$R/wait.log" | head -n 1); ps -o pid,lstart,args -p "$p"; echo "ARM_END $(date -Iseconds)"
""" % (R, L))
ssh = ["C:/Program Files/Git/usr/bin/ssh.exe", "-o", "BatchMode=yes", "-o", "ConnectTimeout=20"]
put_script("MOVE_CONF.json", json.dumps({"cmd133": ssh + ["thsxw@10.4.42.133"], "cmd139": ssh + ["thsxw@10.4.42.139"], "cmd241": ["python", "-B", "D:/Codex/2026-10-23/task-5/cl131_post_seed2_tools/phase_b/ssh_log.py", "10.4.42.241"],
                                         "home139": HOME139, "table_sha": table_sha, "token": TOKEN, "rows_file": R + "/ROWS_S08.json", "rows_limit_s": LIMIT,
                                         "formal139": "/var/tmp/thsxw_mtr_womd08_139_20261212/production/formal", "ref241": R + "/ref_formal"}, indent=1, sort_keys=True) + "\n")
lines = ["%s  %s" % (sha(p.read_bytes()), p.relative_to(O).as_posix()) for p in sorted(O.rglob("*")) if p.is_file()]
(O / "BUILD.txt").write_bytes(("\n".join(lines) + "\n").encode())
print("BUILD_OK files", len(put), "PACKAGE_SHA256.txt", L, "bytes", len(buf.getvalue()))
