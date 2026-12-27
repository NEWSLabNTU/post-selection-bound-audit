nvidia-smi --query-gpu=index,memory.used --format=csv,noheader
date -Is
W=/home/thsxw/cl829_mtr_scoring/site_20261225
cat $W/sup01/sup.log $W/sup01/kept.log | cut -c1-500
echo "--- chain"; tail -n +75 $W/chain/chain.log | cut -c1-400 | tail -14; tail -2 $W/chain/chain.log | cut -c1-300
for p in $(pgrep -f "join_mtr.py|check_dev_sup.py|kept_count.py"); do echo "$p $(ps -o etimes=,time=,rss= -p $p) $(ps -o args= -p $p | grep -o 'join_r[0-9a-z_]*\.json\|check_dev_sup\|kept_count' | head -1) $(awk '/^read_bytes/{printf "%.1f GB disk", $2/1e9}' /proc/$p/io) $(awk '/^rchar/{printf "%.1f GB all", $2/1e9}' /proc/$p/io)"; done
free -g | head -2 | tail -1; df -BG --output=avail /home | tail -1
echo C44_END
