set -eu
umask 077
ulimit -c 0
F=/home/thsxw/cl1329_b2_01/null01/out/densetnt/null_summary.json
test -f "$F" && test ! -L "$F"
test "$(stat -c '%a %U' "$F")" = '600 thsxw' || test "$(stat -c '%a %U' "$F")" = '644 thsxw'
test "$(stat -c '%a' "$(dirname "$F")")" = '700'
G=$(sha256sum "$F" | awk '{print $1}')
if [ "$G" != "261b182bc083b17e8664563ef01608ed561df726cf804021351b08fc681003f3" ]; then echo 'HOLD digest'; exit 1; fi
printf 'RESP '
base64 -w0 "$F"
printf '\n'
