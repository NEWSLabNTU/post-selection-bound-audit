nvidia-smi --query-gpu=index,memory.used,utilization.gpu --format=csv,noheader
date '+%F %T'
tmux -L cl1341free ls; p=$(pgrep -f dress/known241.py | tail -1); echo pid $p; ps -o pid,etimes,pcpu,rss,cmd -p $p | cut -c1-120
awk '/read_bytes/' /proc/$p/io; ls /proc/$p/fd | wc -l; ls -la /proc/$p/fd 2>/dev/null | awk '{print $NF}' | grep home | head -3
cd /home/thsxw/cl1341_first_read_b02/probe; grep -c ' rc 0 ' console.txt; grep -c ' rc ' console.txt; cat console.txt | cut -c1-160
grep -l '^FAIL\|^WRONG' *.txt; for f in free_pass.txt; do cut -c1-400 $f | tail -40; done
