"""Writes fix_133_139.sh: the new cert_check.py beside the old one in the installed packages of 133 and 139 (the programs wait there for the end of the 80 rows; nobody has used the file yet). Starts nothing."""
import base64, hashlib
from pathlib import Path
sha = lambda b: hashlib.sha256(b).hexdigest()
new, v1 = Path("cert_check.py").read_bytes(), sha(Path("cert_check_v1.py").read_bytes())
for h in ("133", "139"):
    assert ("%s  cert_check.py\n" % v1) in Path("../build_03/pkg_%s/PACKAGE_SHA256.txt" % h).read_text()
b = base64.b32encode(new).decode(); b = "\n".join(b[i:i + 120] for i in range(0, len(b), 120))
t = '''set -eu
# CL1166: the fault that stopped 241 at 07:21, in the same file of this host's package. The old file is renamed, nothing is deleted, nothing is started. usage: bash -s 133|139
umask 077
case "$1" in 139) P=/mnt/wd/thsxw/thsxw_mtr_womd06_139_zero_20261214/pkg ;; 133) P=/home/thsxw/labdrive_home/mtr_formal/womd_241_20261205/s06_noise_zero_20261214/pkg ;; *) exit 3 ;; esac
echo "FIX_START $1 $(hostname) $(date -Iseconds)"; cd "$P"
[ "$(sha256sum < cert_check.py | cut -d' ' -f1)" = %s ]; [ ! -e cert_check_v1_099ad915.py ]; [ ! -e PACKAGE_SHA256_R2.txt ]; sha256sum -c --quiet --strict PACKAGE_SHA256.txt; echo OLD_PACKAGE_OK
if pgrep -u thsxw -f '[c]ert_check.py' > /dev/null; then echo "REFUSED in use"; exit 3; fi
base32 -d > cert_check_r2.tmp <<'NEW'
%s
NEW
[ "$(sha256sum < cert_check_r2.tmp | cut -d' ' -f1)" = %s ]
mv -n cert_check.py cert_check_v1_099ad915.py; [ ! -e cert_check.py ]; mv -n cert_check_r2.tmp cert_check.py
sed 's/^%s  cert_check.py$/%s  cert_check.py\\n%s  cert_check_v1_099ad915.py/' PACKAGE_SHA256.txt > PACKAGE_SHA256_R2.txt
sha256sum -c --quiet --strict PACKAGE_SHA256_R2.txt; diff PACKAGE_SHA256.txt PACKAGE_SHA256_R2.txt || true; echo "FIX_OK $(sha256sum cert_check.py) $(date -Iseconds)"
''' % (v1, b, sha(new), v1, sha(new), v1)
with open("fix_133_139.sh", "xb") as f: f.write(t.encode())
print(sha(t.encode()), "fix_133_139.sh")
