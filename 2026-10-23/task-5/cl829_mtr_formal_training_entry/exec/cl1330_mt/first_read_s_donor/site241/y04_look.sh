nvidia-smi --query-gpu=index,memory.used --format=csv,noheader
cd /home/thsxw/cl1344_stops_a01 || exit 1
date '+%F %T'; uptime; free -g | sed -n 2p; df -BG --output=avail /home | tail -1
cat console.txt | cut -c1-300; echo "== chain"; tail -15 chain.txt | cut -c1-300; tail -3 chain/parent.txt 2>/dev/null | cut -c1-300; ls chain/root/admin 2>/dev/null | tr '\n' ' '
echo; echo "== many"; grep -v " window " many.txt | cut -c1-900; grep " window " many.txt | tail -3
echo "== mine"; ps -u thsxw -o pid=,etimes=,cputimes=,rss=,args= | grep -a "many48\|chain48\|cl1344_stops" | grep -v "grep\|tmux" | cut -c1-120
