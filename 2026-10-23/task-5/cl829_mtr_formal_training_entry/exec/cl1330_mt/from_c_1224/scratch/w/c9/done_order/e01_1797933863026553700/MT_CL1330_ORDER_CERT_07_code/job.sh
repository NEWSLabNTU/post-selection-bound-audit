set -eCu
umask 077
ulimit -c 0
cd /c/Users/12254/AppData/Local/Temp/claude/s/424216203035/scratchpad/w/c9/h/MT_CL1330_ORDER_CERT_07_code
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
env -i HOME=/c/Users/12254/AppData/Local/Temp/claude/s/424216203035/scratchpad/w/c9/h USER=thsxw LOGNAME=thsxw PATH=/usr/bin:/bin LC_ALL=C.UTF-8 /usr/bin/nice -n 19 /c/Users/12254/AppData/Local/Temp/claude/s/424216203035/scratchpad/w/c9/bin/ionice -c 3 /c/Users/12254/AppData/Local/Temp/claude/s/424216203035/scratchpad/w/c9/bin/python3 -IBS "$PWD/supervisor.py" 27e95c4046596348a3e110dbd9da951e8a4678cc33a7e4db4725b4002dde59c7 > controller.log 2>&1
