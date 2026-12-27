nvidia-smi --query-gpu=index,memory.used --format=csv,noheader
date -Is
W=/home/thsxw/cl829_mtr_scoring/site_20261225
tail -n 6 $W/chain/chain.log | cut -c1-260
ps -o pid,ppid,etimes,time,rss,stat,args -u thsxw | grep "make_world\|fit\|cl449\|supervis\|rehearse_mtr\|run_cl807\|scoring_entries\|check_dev" | grep -v grep | cut -c1-230 | head -30
ls -la $W/chain/world | head -30
find $W/chain/world -maxdepth 3 -newermt "-20 min" -type f | head -20
grep -v "^PASS R03" $W/full_s06.log | cut -c1-240 | tail -5
grep -v "^PASS R03" $W/full_s07.log | cut -c1-240 | tail -5
cat /proc/loadavg
echo C16_END
