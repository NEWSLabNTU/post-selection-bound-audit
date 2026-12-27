set -eu
umask 077
ulimit -c 0
F=/home/thsxw/cl1329_resp_dt_b02/densetnt/summary.json
test -f "$F" && test ! -L "$F"
test "$(stat -c '%a %U' "$F")" = '600 thsxw' || test "$(stat -c '%a %U' "$F")" = '644 thsxw'
test "$(stat -c '%a' "$(dirname "$F")")" = '700'
G=$(sha256sum "$F" | awk '{print $1}')
if [ "$G" != "0c555fb0c44b80647b1e0dbe6df6c8b0b81ed3bc260c0dcbdcbd2b0afd023a09" ]; then echo 'HOLD digest'; exit 1; fi
printf 'RESP '
base64 -w0 "$F"
printf '\n'
