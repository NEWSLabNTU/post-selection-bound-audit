set -eu
umask 077
ulimit -c 0
F=/home/thsxw/cl1329_resp_dt01/densetnt/summary.json
test -f "$F" && test ! -L "$F"
test "$(stat -c '%a %U' "$F")" = '600 thsxw' || test "$(stat -c '%a %U' "$F")" = '644 thsxw'
test "$(stat -c '%a' "$(dirname "$F")")" = '700'
G=$(sha256sum "$F" | awk '{print $1}')
if [ "$G" != "0255b4691ed1bc78bb7197d48be3a15a32a8da77ee1cdf1d34edf27c17dd752e" ]; then echo 'HOLD digest'; exit 1; fi
printf 'RESP '
base64 -w0 "$F"
printf '\n'
