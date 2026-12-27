set -eu
umask 077
ulimit -c 0
F=/home/thsxw/cl1329_sec4_01/out/densetnt/sec4_densetnt.txt
test -f "$F" && test ! -L "$F"
test "$(stat -c '%a %U' "$F")" = '600 thsxw' || test "$(stat -c '%a %U' "$F")" = '644 thsxw'
test "$(stat -c '%a' "$(dirname "$F")")" = '700'
G=$(sha256sum "$F" | awk '{print $1}')
if [ "$G" != "2de543b83ceee2c53f397beda0ce8a5c9d92824a840de7f3ad0ef2fed7e348fe" ]; then echo 'HOLD digest'; exit 1; fi
printf 'RESP '
base64 -w0 "$F"
printf '\n'
