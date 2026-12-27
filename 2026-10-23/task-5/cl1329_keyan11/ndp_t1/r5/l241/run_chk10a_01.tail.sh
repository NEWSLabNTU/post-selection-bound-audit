EOF_CHK10A_01
G=$(sha256sum "$R/launch/chk10a_01.py" | awk '{print $1}')
say "CHK_FILE $G"
if [ "$G" != "$CHK" ]; then say "STOP check digest"; exit 3; fi
say "LOCATOR_STAT $(stat -c 'size=%s mtime=%y' "$LOC")"
say "DENSE_PROVIDER $(sha256sum "$DP" | awk '{print $1}')"
cd "$R" || exit 3
T0=$(date +%s)
nice -n 19 ionice -c3 $ENVV "$PY" -I -B "$R/launch/chk10a_01.py" "$R" > "$R/launch/chk10a.txt" 2> "$R/launch/chk10a.err" < /dev/null
RC=$?
say "CHK rc=$RC seconds=$(( $(date +%s) - T0 ))"
cat "$R/launch/chk10a.txt"
tail -c 3000 "$R/launch/chk10a.err"
say "AFTER real_root=$( [ -e "$RF" ] && echo EXISTS || echo ABSENT ) restricted=$( [ -e "$R/restricted" ] && echo EXISTS || echo ABSENT ) journal=$(ls -A "$R/journal" | wc -l) admin=$(ls -A "$R/admin" | wc -l)"
say "CHK10A end"
