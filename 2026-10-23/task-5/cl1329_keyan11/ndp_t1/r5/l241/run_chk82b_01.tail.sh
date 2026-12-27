EOF_CHK82B_01
G=$(sha256sum "$R/launch/chk82b_01.py" | awk '{print $1}')
say "CHK_FILE $G"
if [ "$G" != "$CHK" ]; then say "STOP check digest"; exit 3; fi
cd "$R" || exit 3
T0=$(date +%s)
nice -n 19 ionice -c3 $ENVV "$PY" -I -B "$R/launch/chk82b_01.py" "$R" > "$R/launch/chk82b.txt" 2> "$R/launch/chk82b.err" < /dev/null
RC=$?
say "CHK rc=$RC seconds=$(( $(date +%s) - T0 ))"
cat "$R/launch/chk82b.txt"
tail -c 3000 "$R/launch/chk82b.err"
say "AFTER real_root=$( [ -e "$RF" ] && echo EXISTS || echo ABSENT ) restricted=$( [ -e "$R/restricted" ] && echo EXISTS || echo ABSENT )"
say "MEM_AVAILABLE_KIB_AFTER $(awk '/^MemAvailable:/{print $2}' /proc/meminfo)"
say "CHK82B end"
