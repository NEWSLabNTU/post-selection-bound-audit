echo "=== precheck only: nothing sent"
watcher_same || halt "watcher changed during the precheck" 3
mx_same || halt "M_X changed during the precheck" 3
after_report
date -Iseconds
echo "PRECHECK_PASS"
echo "=== end"
