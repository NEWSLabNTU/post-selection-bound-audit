set -eu
umask 077
test "$(hostname)" = newslab-118-server
test "$(id -un)" = thsxw
test "$#" = 5
case "$2" in DT-B1-CL1322-07-a01|DT-B1-CL1322-08-a01) ;; *) exit 70;; esac
for key in "$3" "$4" "$5"; do [[ $key =~ ^[0-9a-f]{64}$ ]]; done
cd "/mnt/renegade/thsxw/$2"
test "$(pwd -P)" = "/mnt/renegade/thsxw/$2"
test "$(sha256sum package/MANIFEST.B1|cut -d' ' -f1)" = "$3"
test "$(sha256sum package/issue.sh|cut -d' ' -f1)" = "$5"
case "$1" in
 PLAN)
  test ! -e admit
  /bin/bash "$PWD/package/issue.sh" "$1" "$2" "$3" "$4";;
 B1)
  test ! -e issue
  test "$(cat admit/rc)" = 0
  test "$(sha256sum "$4.json" | cut -d' ' -f1)" = "$4"
  export TMPDIR="$PWD" HOME="$PWD"
  /usr/bin/tmux -S "$PWD/admit/session.sock" -f /dev/null new-session -d -s "$2" -c "$PWD" /bin/bash "$PWD/package/issue.sh" "$1" "$2" "$3" "$4"
  echo "REQUESTED $2";;
 *) exit 71;;
esac
