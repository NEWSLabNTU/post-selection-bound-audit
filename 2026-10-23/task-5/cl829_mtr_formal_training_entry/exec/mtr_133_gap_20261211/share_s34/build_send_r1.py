"""Writes PACKAGE_SHA256.txt and the two sender scripts (base64 tar, unpacked into thsxw_mtr_womd_share_pkg_20261212)."""
import base64, gzip, hashlib, io, tarfile
F = ["noise_share.py", "noise_share_driver.sh", "claim_r1.sh", "share_queue_r1.sh", "SHARE_TABLE.txt", "rehearse_share_queue_r1.sh", "rehearse_share_driver_r1.sh",
     "fault_share_r1.py", "compare_share_r1.py", "nas_write_test_r2.py", "install_share_r1.sh"]
data = {f: open(f, "rb").read() for f in F}
assert not any(b"\r" in d for d in data.values())
sums = "".join("%s  %s\n" % (hashlib.sha256(data[f]).hexdigest(), f) for f in F); data["PACKAGE_SHA256.txt"] = sums.encode()
open("PACKAGE_SHA256.txt", "x", newline="\n").write(sums)
buf = io.BytesIO()
with tarfile.open(fileobj=buf, mode="w") as t:
    for f in data:
        i = tarfile.TarInfo(f); i.size = len(data[f]); i.mode = 0o600; t.addfile(i, io.BytesIO(data[f]))
blob = gzip.compress(buf.getvalue(), mtime=0); text = base64.encodebytes(blob).decode()
for h, p in (("139", "/mnt/wd/thsxw"), ("133", "/var/tmp")):
    P = p + "/thsxw_mtr_womd_share_pkg_20261212"
    open("../records/SEND_SHARE_PKG_%s.sh" % h, "x", newline="\n").write("set -eu; umask 077; mkdir -p %s; cd %s; [ ! -e PACKAGE_SHA256.txt ]\nbase64 -d > pkg.tgz <<'B64'\n%sB64\n"
        "[ \"$(sha256sum < pkg.tgz | cut -d' ' -f1)\" = %s ]; tar --no-same-owner -xzf pkg.tgz\nbash install_share_r1.sh %s\n" % (P, P, text, hashlib.sha256(blob).hexdigest(), h))
print(sums)
