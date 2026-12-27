EOF_CHK10B_01
G=$(sha256sum "$R/launch/chk10b_01.py" | awk '{print $1}')
say "CHK_FILE $G"
if [ "$G" != "$CHK" ]; then say "STOP check digest"; exit 3; fi
say "LOCATOR_STAT_BEFORE $(stat -c 'size=%s mtime=%y ctime=%z' "$LOC")"
cd "$R" || exit 3
T0=$(date +%s)
nice -n 19 ionice -c3 $ENVV "$PY" -I -B "$R/launch/chk10b_01.py" "$R" > "$R/launch/chk10b.txt" 2> "$R/launch/chk10b.err" < /dev/null
RC=$?
say "CHK rc=$RC seconds=$(( $(date +%s) - T0 ))"
say "LOCATOR_STAT_AFTER $(stat -c 'size=%s mtime=%y ctime=%z' "$LOC")"
cat "$R/launch/chk10b.txt"
tail -c 3000 "$R/launch/chk10b.err"
say "AFTER real_root=$( [ -e "$RF" ] && echo EXISTS || echo ABSENT ) restricted=$( [ -e "$R/restricted" ] && echo EXISTS || echo ABSENT ) journal=$(ls -A "$R/journal" | wc -l) admin=$(ls -A "$R/admin" | wc -l)"
say "CHK10B end"
