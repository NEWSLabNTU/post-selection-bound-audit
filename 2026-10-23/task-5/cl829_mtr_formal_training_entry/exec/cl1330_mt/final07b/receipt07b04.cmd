set -eu
date -Is
test "$(id -un)" = thsxw
cd /home/thsxw/MT_CL1330_07B
test "$(pwd -P)" = /home/thsxw/MT_CL1330_07B
sha256sum --quiet -c - <<'PIN'
65d9dd1a992ab77f4be6a2439e7736a3cd86ee1f6a1bf029c52ae6a953160807  exception30/receive07b.py
a79109510e7e127b1351c293308240d95aae5072e13907eb77f7d8fb2b9c807e  authority.json
PIN
/usr/bin/python3 -IBS exception30/receive07b.py a79109510e7e127b1351c293308240d95aae5072e13907eb77f7d8fb2b9c807e
