nvidia-smi --query-gpu=index,memory.used --format=csv,noheader
date -Is
W=/home/thsxw/cl829_mtr_scoring/site_20261225
tail -n 1 $W/copy.log; tail -n 4 $W/index_all.log; grep -c "^PASS" $W/small_s06_b.log; grep "FAIL" $W/small_s06_b.log | head -5 | cut -c1-300; tail -n 3 $W/small_s06_b.log | cut -c1-260
echo == full06; tail -n 3 $W/full_s06.log | cut -c1-300; echo == full07; tail -n 3 $W/full_s07.log | cut -c1-300
echo == chain; tail -n 8 $W/chain/chain.log | cut -c1-500
free -g | sed -n 2p; df -BG --output=avail /home | tail -1; uptime
echo C08_END
