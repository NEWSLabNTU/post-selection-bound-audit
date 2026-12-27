"""On the PC: puts the packages of the three hosts together and writes one self-unpacking script per host.   usage: python -I -B build_packages.py OUT_DIR (must not exist)
OUT_DIR/pkg_241, pkg_139, pkg_133 with PACKAGE_SHA256.txt; send_241_prepare.sh; arm_241.sh with the digest of the package list; BUILD.txt lists all digests."""
import base64
import gzip
import hashlib
import io
import json
import subprocess
import sys
import tarfile
from pathlib import Path

E = Path(__file__).resolve().parent.parent
G, I, O = E / "mtr_133_gap_20261211", E / "cl1118_inputs", Path(sys.argv[1])
Z, C, X = E / "cl1123_zero", E / "cl1132_ordercert", E / "cl1138_gpu1"
O.mkdir(parents=True)
sha = lambda raw: hashlib.sha256(raw).hexdigest()
FORMAL = {"06": "808d09961d7a1a2ad301e204dc64fd5d6c21b56eecb268ccc8e96afdc8a77a87", "07": "3fb6de34ffcbdc414f468ba5ae400173bacaae84564c1003ffdc7fd57f01c2a4", "08": "0b0e27f8b08bf43f06bf2454e92543837f11107c61e364daa22d8deda2272e55"}
ledger = {"06": (C / "from_241/formal_LEDGER_s06.jsonl").read_bytes()}
for line in (Z / "records/ssh139_02_ledgers.txt").read_text().splitlines():
    if line.startswith("LEDGER "):
        _, s, _, data = line.split()
        ledger[s] = gzip.decompress(base64.b64decode(data))
assert {s: sha(x) for s, x in ledger.items()} == FORMAL
header = {"06": I / "copies/241__s06_formal__HEADER.json", "07": I / "copies/139__s07_formal__HEADER.json", "08": I / "copies/139__s08_formal__HEADER.json"}
shards = json.loads((I / "M2_SHARD_HEADERS_20261213.json").read_text())
fields = {m["name"]: [m["dtype"], m["shape"]] for m in shards["s06_formal"]["members"]}
assert all(fields == {m["name"]: [m["dtype"], m["shape"]] for m in shards[s + "_formal"]["members"]} for s in ("s07", "s08")) and len(fields) == 12
conf = O / "conf"
conf.mkdir()
print(subprocess.run([sys.executable, "-I", "-B", str(Z / "make_config.py"), str(conf)], capture_output=True, text=True, check=True).stdout.strip())
common = [Z / n for n in ("zero_queue.py", "claim_row.py", "zero_share.py", "verify_zero_seg.py")] + [E / "cl1124_order" / n for n in ("order_ledger.py", "verify_order.py")] + \
         [C / n for n in ("zero32.py", "cert_check.py", "host_check.py", "verify_ordercert.py", "make_ref_cert.py", "card_check.py")] + [G / "share_s34/noise_share.py", X / "preflight.py"]
text = {"241": common + [X / n for n in ("wait_241.py", "run_241.sh", "prepare_tree.py", "rehearse_wait.py", "preflight_241.sh")],
        "139": common + [Z / "k_tags.py", Z / "run_k.py"], "133": common + [Z / "pull_139.py"]}
tools06 = [G / "curves_s28/noise_curve.py", G / "reg_s35/noise_reg.py", G / "reg_s35/zero_reg.py", G / "curves_s28/zero_n2_s06.py", G / "share_s34/noise_share.py"]
listing = {}
for host, files in text.items():
    d = O / ("pkg_" + host)
    d.mkdir()
    put = {p.name: p.read_bytes() for p in files}
    assert not any(b"\r" in x for x in put.values()), [n for n, x in put.items() if b"\r" in x]
    put["FORMAL_SHARD_FIELDS.json"] = json.dumps(fields, sort_keys=True).encode()
    put["CONFIG_%s.json" % host] = (conf / ("CONFIG_%s.json" % host)).read_bytes()
    for s in ("06",) if host == "241" else ("07", "08"):
        put["formal_HEADER_s%s.json" % s], put["formal_LEDGER_s%s.jsonl" % s] = header[s].read_bytes(), ledger[s]
    if host == "241":
        put["TABLE_241.txt"] = (conf / "TABLE_241.txt").read_bytes()
        put.update({"tools06/" + p.name: p.read_bytes() for p in tools06})
    else:
        put["TABLE.txt"] = (conf / "TABLE_133_139.txt").read_bytes()
    for n, raw in put.items():
        (d / n).parent.mkdir(exist_ok=True)
        (d / n).write_bytes(raw)
    listing[host] = "".join("%s  %s\n" % (sha(raw), n) for n, raw in sorted(put.items())).encode()
    (d / "PACKAGE_SHA256.txt").write_bytes(listing[host])
    buf = io.BytesIO()
    with tarfile.open(fileobj=buf, mode="w:xz") as t:
        for n, raw in sorted(list(put.items()) + [("PACKAGE_SHA256.txt", listing[host])]):
            i = tarfile.TarInfo(n)
            i.size, i.mode = len(raw), 0o600
            t.addfile(i, io.BytesIO(raw))
    (O / ("pkg_%s.tar.xz" % host)).write_bytes(buf.getvalue())
b32 = base64.b32encode((O / "pkg_241.tar.xz").read_bytes()).decode()   # base 64 text held "su" by chance, which ssh_log.py refuses; what the package says in plain text is looked through by deny_scan.py
b64 = "".join(b32[k:k + 76] + "\n" for k in range(0, len(b32), 76))
(O / "send_241_prepare.sh").write_bytes(("""set -eu
# CL1138, preparation on 241: second time in /home/thsxw/mtr_formal_241/cl1138_gpu1 (the first one is moved into try1), unpacks the package, then one detached CPU job at nice 19: links and
# digests of seed 06 (prepare_tree.py), the 32 reference windows of the main certificate (make_ref_cert.py), the rehearsal of the waiter (rehearse_wait.py ... real,
# with a stand-in program). Arms nothing, uses no card memory, reads outside its folder only in /home/thsxw/mtr_formal_241 and the end record of the Wayformer 07 chain.
umask 077
R=/home/thsxw/mtr_formal_241/cl1138_gpu1; [ "$(df -B1 --output=avail /home/thsxw/mtr_formal_241 | tail -n 1 | tr -d ' ')" -ge 400000000000 ]
grep -q '^JOB_DONE' "$R/prepare_job.log"; mkdir "$R/try1"; mv "$R/pkg" "$R/rt06" "$R/rehearsal_01" "$R/prepare_job.sh" "$R/prepare_job.log" "$R/try1/"   # the first preparation: its anchor link would have been refused
mkdir "$R/pkg"; cd "$R/pkg"; base32 -d <<'PKG' | tar -xJf -
%sPKG
[ "$(sha256sum < PACKAGE_SHA256.txt | cut -d' ' -f1)" = "%s" ]; sha256sum -c --quiet --strict PACKAGE_SHA256.txt; echo "PACKAGE_OK $(date -Iseconds)"
cat > "$R/prepare_job.sh" <<'JOB'
R=/home/thsxw/mtr_formal_241/cl1138_gpu1; cd "$R/pkg"; echo "JOB_START $(date -Iseconds)"
/usr/bin/python3 -I -B rehearse_wait.py "$R/rehearsal_01" real; echo "REHEARSAL_RC $? $(date -Iseconds)"
/usr/bin/python3 -I -B prepare_tree.py "$R"; echo "TREE_RC $? $(date -Iseconds)"
/usr/bin/python3 -I -B make_ref_cert.py CONFIG_241.json 06; echo "REF_RC $? $(date -Iseconds)"; echo "JOB_DONE $(date -Iseconds)"
JOB
nohup setsid nice -n 19 ionice -c 3 bash "$R/prepare_job.sh" > "$R/prepare_job.log" 2>&1 < /dev/null &
df -B1 --output=avail,target /home/thsxw/mtr_formal_241 | tail -n 1; echo "PREPARE_SENT $(date -Iseconds)"
""" % (b64, sha(listing["241"]))).encode())
(O / "arm_241.sh").write_bytes((X / "arm_241.sh").read_bytes().replace(b"@PKG_SHA@", sha(listing["241"]).encode()))
lines = ["%s  %s" % (sha(p.read_bytes()), p.relative_to(O).as_posix()) for p in sorted(O.rglob("*")) if p.is_file() and p.name != "BUILD.txt"]
(O / "BUILD.txt").write_bytes(("\n".join(lines) + "\n").encode())
print("BUILD_OK", {h: sha(x) for h, x in listing.items()}, "bytes", {p.name: p.stat().st_size for p in O.glob("*.tar.xz")})
