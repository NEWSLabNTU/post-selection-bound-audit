set -eu
umask 077
ulimit -c 0
F0=/home/thsxw/cl1329_deep_1225/out/densetnt/rec.txt
test -f "$F0" && test ! -L "$F0"
test "$(stat -c '%a %U' "$F0")" = '600 thsxw'
test "$(stat -c '%a' "$(dirname "$F0")")" = '700'
G=$(sha256sum "$F0" | awk '{print $1}')
if [ "$G" != "ceb741de7811234a92262ccd9df80696f35a02a9edeb489e480ff9f8a87bee19" ]; then echo 'HOLD digest'; exit 1; fi
F1=/home/thsxw/cl1329_deep_1225/out/densetnt/merge_densetnt.txt
test -f "$F1" && test ! -L "$F1"
test "$(stat -c '%a %U' "$F1")" = '600 thsxw'
test "$(stat -c '%a' "$(dirname "$F1")")" = '700'
G=$(sha256sum "$F1" | awk '{print $1}')
if [ "$G" != "e7bcf9bf40e65fd6d95808c1f82a89d27120262c49ead0d96f8415182657140b" ]; then echo 'HOLD digest'; exit 1; fi
printf 'RESP '
base64 -w0 "$F0"
printf ' '
base64 -w0 "$F1"
printf '\n'
