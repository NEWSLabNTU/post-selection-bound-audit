#!/usr/bin/env bash
# CL471 supplement 05: every branch of watch_launch_v4.sh with a stand-in ssh (a shell function exported to the child); no host is contacted.
H="$(cd "$(dirname "$0")/.." && pwd)"
W="$H/remote/watch_launch_v4_1.sh"
sha256sum "$W"; bash -n "$W" && echo "syntax ok"
ssh() { case "$*" in *10.4.42.241*) return "${RC241:-0}";; *) echo "$STANDIN";; esac; }
export -f ssh
H_OK=300000000000; T_OK=4000000000000
pass=0; fail=0
check() { # name expected_rc expected_text mode ack
  out=$(bash "$W" "$4" "$5" once 2>&1); rc=$?
  echo "--- $1 rc=$rc (expected $2)"; echo "$out"
  if [ "$rc" = "$2" ] && [[ $out == *"$3"* ]]; then pass=$((pass+1)); echo "RESULT ok"; else fail=$((fail+1)); echo "RESULT FAIL"; fi
}
line() { export STANDIN="first1000=$1 alerts=$2 daemon=$3 ok=$4 sums=no home_avail=$5 tmp3_avail=$6 last=x"; }
export RC241=0
line 0 0 1 12 $H_OK $T_OK;                 check normal 9 "home_avail=$H_OK" launch ""
line 2 0 1 20 $H_OK $T_OK;                 check launched 0 LAUNCHED_AND_1000 launch ""
line 2 0 1 20 $H_OK $T_OK;                 check alerts_mode_keeps_watching 9 "first1000=2" alerts ""
line 0 1 1 20 $H_OK $T_OK;                 check alert 6 ALERT_PRESENT launch ""
line 0 0 0 12 $H_OK $T_OK;                 check daemon_gone 5 DAEMON_GONE launch ""
line 0 0 1 12 1000000000 $T_OK;            check home_low 7 "DISK_LOW home" launch ""
line 0 0 1 12 1000000000 $T_OK;            check home_low_acked 9 "DISK_LOW home" launch home
line 0 0 1 12 $H_OK 1000000000;            check tmp3_low 7 "DISK_LOW tmp3" launch ""
line 0 0 1 12 $H_OK 1000000000;            check tmp3_low_acked 9 "DISK_LOW tmp3" launch home,tmp3
line 0 0 1 12 $H_OK 1000000000;            check tmp3_low_other_acked 7 "DISK_LOW tmp3" launch home
line 0 0 1 12 $H_OK 500000000000;          check tmp3_line_counts_batches_left 7 "DISK_LOW tmp3" launch ""
line 0 0 1 20 $H_OK 500000000000;          check tmp3_line_all_batches_in 9 "tmp3_avail=500000000000" launch ""
line 0 1 1 12 1000000000 $T_OK;            check alert_before_disk 6 "DISK_LOW home" launch ""
line 0 0 1 12 "" $T_OK;                    check home_unread 9 "DISK_UNREAD home" launch ""
export STANDIN="";                         check no_reading_142 9 "no complete reading" launch ""
export RC241=255;                          check host241_unreachable 9 "241 unreachable" launch ""
echo "WATCHER_TEST pass=$pass fail=$fail"
[ "$fail" = 0 ]
