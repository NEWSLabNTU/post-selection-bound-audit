set -eCu
umask 077
ulimit -c 0
cd /c/Users/12254/AppData/Local/Temp/claude/s/424216203035/scratchpad/w/g4/h/MT_CL1330_ORDER_CERT_08_code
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
env -i HOME=/c/Users/12254/AppData/Local/Temp/claude/s/424216203035/scratchpad/w/g4/h USER=thsxw LOGNAME=thsxw PATH=/usr/bin:/bin LC_ALL=C.UTF-8 /usr/bin/nice -n 19 /c/Users/12254/AppData/Local/Temp/claude/s/424216203035/scratchpad/w/g4/bin/ionice -c 3 /c/Users/12254/AppData/Local/Temp/claude/s/424216203035/scratchpad/w/g4/bin/python3 -IBS "$PWD/supervisor.py" f2234ea5cc1c219d00172df401a9c55800bf6c00d6ce66d9e4bb04299a051886 > controller.log 2>&1
