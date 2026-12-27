set -eCu
umask 077
ulimit -c 0
cd /home/thsxw/MT_CL1330_ORDER_CERT_08_code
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
env -i HOME=/home/thsxw USER=thsxw LOGNAME=thsxw PATH=/usr/bin:/bin LC_ALL=C.UTF-8 /usr/bin/nice -n 19 /usr/bin/ionice -c 3 /usr/bin/python3 -IBS "$PWD/supervisor.py" 1e24653ab58cc3475a7c8a46a87b14f426d7390b9a511668038fc4b2975399a4 > controller.log 2>&1
