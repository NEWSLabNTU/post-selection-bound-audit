nvidia-smi --query-gpu=index,memory.used --format=csv,noheader
date '+%F %T'; uptime; free -g | sed -n 2p; df -BG --output=avail /home | tail -1
cd /home/thsxw/cl1344_stops_a01 || exit 1
ls; echo "== console"; cut -c1-300 console.txt
echo "== chain"; cut -c1-700 chain.txt | tail -60; ls chain/root/admin 2>/dev/null | tr '\n' ' '
echo; echo "== many"; grep -v " window " many.txt; grep " window " many.txt | tail -3
echo "== full"; cut -c1-300 /home/thsxw/cl1344_full_a01/full/console.txt; ls /home/thsxw/cl1344_full_a01/full
tail -3 /home/thsxw/cl1344_full_a01/full/set.txt 2>/dev/null | cut -c1-300; tail -12 /home/thsxw/cl1344_full_a01/full/run.txt 2>/dev/null | cut -c1-500
echo "== mine"; ps -u thsxw -o pid=,etimes=,cputimes=,rss=,psr=,args= | grep -a "cl1344\|many48\|chain48\|rehearsal/" | grep -v "grep\|tmux" | cut -c1-150
