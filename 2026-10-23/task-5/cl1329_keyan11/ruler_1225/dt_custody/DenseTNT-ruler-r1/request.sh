set -eu
umask 077
ulimit -c 0
F=/home/thsxw/cl1329_ruler_1225/densetnt/t2.json
test -f "$F" && test ! -L "$F"
test "$(stat -c '%a %U' "$F")" = '600 thsxw' || test "$(stat -c '%a %U' "$F")" = '644 thsxw'
test "$(stat -c '%a' "$(dirname "$F")")" = '700'
G=$(sha256sum "$F" | awk '{print $1}')
if [ "$G" != "000b59be969dd47ec2040f3474c777785e142ae70c3d75667d5406cfaa53864c" ]; then echo 'HOLD digest'; exit 1; fi
printf 'RESP '
base64 -w0 "$F"
printf '\n'
