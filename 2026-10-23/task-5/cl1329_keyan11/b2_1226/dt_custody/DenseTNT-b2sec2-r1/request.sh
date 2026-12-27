set -eu
umask 077
ulimit -c 0
F=/home/thsxw/cl1329_b2_01/sec2run01/out/densetnt/b2sec2_densetnt.txt
test -f "$F" && test ! -L "$F"
test "$(stat -c '%a %U' "$F")" = '600 thsxw' || test "$(stat -c '%a %U' "$F")" = '644 thsxw'
test "$(stat -c '%a' "$(dirname "$F")")" = '700'
G=$(sha256sum "$F" | awk '{print $1}')
if [ "$G" != "e2c0418d3a35d38bb927240cd63071ab48c88bb3e346f943ebefb0657720f52c" ]; then echo 'HOLD digest'; exit 1; fi
printf 'RESP '
base64 -w0 "$F"
printf '\n'
