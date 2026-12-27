"""Decode the base64 block between CONFIG_B64_BEGIN and CONFIG_B64_END of one wrapper stdout into OUT (exclusive create);
print its size and SHA-256. usage: python -I -B decode_config_r1.py STDOUT OUT"""
import base64
import hashlib
import sys

src, out = sys.argv[1], sys.argv[2]
lines = open(src, "rb").read().decode("utf-8").splitlines()
i = lines.index("CONFIG_B64_BEGIN")
j = lines.index("CONFIG_B64_END")
if j != i + 2:
    sys.exit("DECODE_REFUSED expected one base64 line, found %d" % (j - i - 1))
data = base64.b64decode(lines[i + 1], validate=True)
with open(out, "xb") as f:
    f.write(data)
print("DECODED", len(data), hashlib.sha256(data).hexdigest())
