echo "=== 3 one TERM to the watcher PID only"
watcher_same || halt "watcher changed before the TERM; nothing sent" 3
p=$WP
echo "term_at=$(date -Iseconds) pid=$p"
kill -TERM "$p" || halt "the TERM was not accepted" 5
echo "term_sent=1"
i=0
while ! watcher_gone; do
  i=$((i+1))
  [ $i -ge 30 ] && halt "watcher still present 30 s after the TERM; nothing more sent" 6
  sleep 1
done
echo "watcher_gone=1 after_s=$i at=$(date -Iseconds)"
echo "=== 4 M_X after the TERM"
mx_same || halt "M_X identity changed or an end record appeared" 7
S1=$(step_count)
i=0
while :; do
  sleep 5
  S2=$(step_count)
  [ "$S2" -gt "$S1" ] && break
  i=$((i+1))
  [ $i -ge 48 ] && halt "step log did not advance in 240 s" 8
done
mx_same || halt "M_X identity changed while the step log was read" 7
echo "mx_alive=1 steps_before=$S0 steps_after_term=$S1 steps_later=$S2 at=$(date -Iseconds)"
after_report
echo "PAUSE_PASS"
echo "=== end"
