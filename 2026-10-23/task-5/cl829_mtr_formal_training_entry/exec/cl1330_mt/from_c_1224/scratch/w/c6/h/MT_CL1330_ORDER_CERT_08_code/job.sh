set -eCu
umask 077
ulimit -c 0
cd /c/Users/12254/AppData/Local/Temp/claude/s/424216203035/scratchpad/w/c6/h/MT_CL1330_ORDER_CERT_08_code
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
env -i HOME=/c/Users/12254/AppData/Local/Temp/claude/s/424216203035/scratchpad/w/c6/h USER=thsxw LOGNAME=thsxw PATH=/usr/bin:/bin LC_ALL=C.UTF-8 /usr/bin/nice -n 19 /c/Users/12254/AppData/Local/Temp/claude/s/424216203035/scratchpad/w/c6/bin/ionice -c 3 /c/Users/12254/AppData/Local/Temp/claude/s/424216203035/scratchpad/w/c6/bin/python3 -IBS "$PWD/supervisor.py" a07fa202bbb696d2e3d973ef3698be74055d9d5ccc360bbf4246001548af282f > controller.log 2>&1
