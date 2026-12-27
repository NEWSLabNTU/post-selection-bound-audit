# Read-only (research 11, 2026-12-25): progress of the formal NDPNet T1 rejoin (stage 2) on 241.
# Lists only the rejoin root's journal and admin names and my own processes; opens no restricted file.  Writes nothing.
set -u
RX=/home/thsxw/cl1330_ndp_t1_NDPNet-CL1330-T1-a01_rejoin_r01
echo "STEP host $(date '+%F %T %z')"
ls -la "$RX/journal" 2>&1 | cut -c1-120
ls -la "$RX" 2>&1 | cut -c1-120
ps -eo pid,psr,ni,etime,rss,args | grep -F "$RX" | grep -v grep | cut -c1-200
date '+DATE %F %T %z'
