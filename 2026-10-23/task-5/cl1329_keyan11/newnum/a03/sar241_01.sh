set -u
# Research 11, 241, READ-ONLY. System-wide CPU history (sysstat or similar) for the hours of the closed a02 run
# (2026-12-18 11:30 to 12-19 02:06). Nothing of a02 or of any account is opened; nothing is written or started.
date -Is
which sar sadf atop pcp netdata prometheus-node-exporter 2>/dev/null
ls -la /var/log/sysstat /var/log/sa /var/log/atop /var/log/pcp 2>&1 | head -40
grep -hE 'ENABLED|SA1_OPTIONS|HISTORY' /etc/default/sysstat /etc/sysstat/sysstat 2>/dev/null | head
for d in 18 19; do
  for f in /var/log/sysstat/sa$d /var/log/sa/sa$d; do
    test -r $f && { echo "== $f"; LC_ALL=C sar -u -f $f 2>&1 | head -160; }
  done
done
date -Is
