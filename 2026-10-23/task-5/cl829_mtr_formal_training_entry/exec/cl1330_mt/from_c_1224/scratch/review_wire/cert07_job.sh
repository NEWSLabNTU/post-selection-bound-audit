set -eCu
umask 077
ulimit -c 0
cd /home/thsxw/MT_CL1330_ORDER_CERT_07_code
finish(){
 rc=$?
 trap - EXIT
 printf '%s\n' "$rc" > .pending_EXIT
 ln .pending_EXIT EXIT
 exit "$rc"
}
trap finish EXIT
sha256sum --quiet -c checksums
exec </dev/null
env -i HOME=/home/thsxw USER=thsxw LOGNAME=thsxw PATH=/usr/bin:/bin LC_ALL=C.UTF-8 /usr/bin/nice -n 19 /usr/bin/ionice -c 3 /usr/bin/python3 -IBS "$PWD/supervisor.py" 4fcf22af39134b452ebac33f1df41e6421bfe5e60d15a0cbfafa355f8a3eb09a > controller.log 2>&1
