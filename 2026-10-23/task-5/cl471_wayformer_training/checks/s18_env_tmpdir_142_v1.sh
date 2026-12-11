# CL555 ruling 1 addition 3: read-only, on 142 after start r3 and again after training began: TMPDIR in the environment of the daemon v3.2,
# of each training process (main and data processes alike match train_entry.py; a match whose parent also matches is a data process).
# Our own processes only (pgrep -u thsxw); one level of our own /tmp3/thsxw_wf/formal_tmp is listed.  Prints only; no signal; writes nothing.
nvidia-smi --query-gpu=index,memory.used --format=csv,noheader
echo "NOW $(date -Iseconds)"
D=/tmp3/thsxw_wf/formal_tmp
envof() { tr '\0' '\n' < "/proc/$1/environ" 2> /dev/null | grep '^TMPDIR=' | tr '\n' ' '; }
for p in $(pgrep -u thsxw -f '[f]ormal_daemon_v3_2[.]py'); do echo "DAEMON pid=$p env=[$(envof "$p")]"; done
all=" $(echo $(pgrep -u thsxw -f '[t]rain_entry[.]py')) "
for p in $all; do
  pp=$(awk '{print $4}' "/proc/$p/stat" 2> /dev/null)
  case "$all" in *" $pp "*) role=data ;; *) role=main ;; esac
  echo "TRAIN pid=$p ppid=$pp role=$role env=[$(envof "$p")]"
done
echo "TMPDIR_DIR $(stat -c '%U %a %F' "$D" 2>&1)"
echo "PYMP_DIRS $(LC_ALL=C ls -A "$D" 2> /dev/null | grep -c '^pymp-')"
echo END_ENV
