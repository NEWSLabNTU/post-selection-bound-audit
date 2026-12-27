set -eCu
umask 077
ulimit -c 0
cd /c/Users/12254/AppData/Local/Temp/claude/s/424216203035/scratchpad/w/i2/h/MT_CL1330_ORDER_CERT_07_code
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
env -i HOME=/c/Users/12254/AppData/Local/Temp/claude/s/424216203035/scratchpad/w/i2/h USER=thsxw LOGNAME=thsxw PATH=/usr/bin:/bin LC_ALL=C.UTF-8 /usr/bin/nice -n 19 /c/Users/12254/AppData/Local/Temp/claude/s/424216203035/scratchpad/w/i2/bin/ionice -c 3 /c/Users/12254/AppData/Local/Temp/claude/s/424216203035/scratchpad/w/i2/bin/python3 -IBS "$PWD/supervisor.py" c19d41c988afd98313d464b450e5cea719f832a29f880930c94e7d7fd36e7284 > controller.log 2>&1
