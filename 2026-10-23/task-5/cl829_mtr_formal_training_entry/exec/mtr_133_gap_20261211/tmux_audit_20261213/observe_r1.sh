set -u
# Read-only recorder for the report of 12-13 12:00 and the later readings; runs in its own tmux window "obs" on 139 and on 133, so that no
# reading depends on a connection from the PC. Every OBS_EVERY s it runs reader_r1.sh (the reads used so far by the PC, unchanged) and
# appends the output to snapshots.log; LATEST.txt is the newest one. Writes only into its own folder; starts nothing, signals nothing,
# deletes nothing, sets no HOLD or GO file, reads no labels. Ends by itself one reading after the queue's SQ_DONE, or after OBS_LIMIT_S.
H=$(cd "$(dirname "$0")" && pwd); cd "$H" || exit 3; EVERY=${OBS_EVERY:-1800}; end=$(( $(date +%s) + ${OBS_LIMIT_S:-432000} )); n=0
Q=${OBS_QUEUE_LOG:-}; [ -n "$Q" ] || for q in /mnt/wd/thsxw/thsxw_mtr_womd_share_pkg_20261212/queue.log /var/tmp/thsxw_mtr_womd_share_pkg_20261212/queue.log; do [ -f "$q" ] && { Q=$q; break; }; done
echo "OBS_START $(date -Iseconds) $(hostname) pid $$ every $EVERY queue $Q"
while [ "$(date +%s)" -lt "$end" ]; do n=$((n+1)); last=0; grep -q ' SQ_DONE ' "$Q" 2>/dev/null && last=1
  { echo "SNAPSHOT $n $(date -Iseconds)"; timeout 300 bash reader_r1.sh < /dev/null 2>&1; echo "SNAPSHOT_END $n rc $?"; } > part.txt; cat part.txt >> snapshots.log; mv -f part.txt LATEST.txt
  echo "OBS_READ $n $(date -Iseconds) $(tail -n 1 LATEST.txt)"; [ $last = 1 ] && { echo "OBS_END queue done"; exit 0; }; sleep "$EVERY"; done; echo "OBS_END time limit"
