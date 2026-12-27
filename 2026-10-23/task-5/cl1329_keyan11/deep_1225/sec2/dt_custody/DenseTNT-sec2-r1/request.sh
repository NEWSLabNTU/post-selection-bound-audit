set -eu
umask 077
ulimit -c 0
F0=/home/thsxw/cl1329_deep_1225/sec2/dtb02/out/densetnt/prop_all.json
test -f "$F0" && test ! -L "$F0"
test "$(stat -c '%a %U' "$F0")" = '600 thsxw'
test "$(stat -c '%a' "$(dirname "$F0")")" = '700'
G=$(sha256sum "$F0" | awk '{print $1}')
if [ "$G" != "35bc8c0254e2988db1338d8a41a7297d41327766b15493e332e17cf7ac1a07e5" ]; then echo 'HOLD digest'; exit 1; fi
F1=/home/thsxw/cl1329_deep_1225/sec2/dtb02/out/densetnt/merge_densetnt.txt
test -f "$F1" && test ! -L "$F1"
test "$(stat -c '%a %U' "$F1")" = '600 thsxw'
test "$(stat -c '%a' "$(dirname "$F1")")" = '700'
G=$(sha256sum "$F1" | awk '{print $1}')
if [ "$G" != "36c17c7e6ec99f1d8db0688020a267d3e2fd82a2f6bf0928f3ba2aea01d20f77" ]; then echo 'HOLD digest'; exit 1; fi
F2=/home/thsxw/cl1329_deep_1225/sec2/s3/out/densetnt/s3_sum_densetnt.txt
test -f "$F2" && test ! -L "$F2"
test "$(stat -c '%a %U' "$F2")" = '600 thsxw'
test "$(stat -c '%a' "$(dirname "$F2")")" = '700'
G=$(sha256sum "$F2" | awk '{print $1}')
if [ "$G" != "de057f28eb26b3f5124f8127c4715a3e72310c35167279eeac422e7b92a215b0" ]; then echo 'HOLD digest'; exit 1; fi
printf 'RESP '
base64 -w0 "$F0"
printf ' '
base64 -w0 "$F1"
printf ' '
base64 -w0 "$F2"
printf '\n'
