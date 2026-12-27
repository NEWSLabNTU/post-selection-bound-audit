nvidia-smi --query-gpu=index,memory.used --format=csv,noheader
date '+%F %T'; uptime; free -g | sed -n 2p; df -BG --output=avail /home /mnt/evo | tr '\n' ' '; echo
A=/home/thsxw/cl1344_full_a01/full
echo "== b16, 60 windows"; cd /mnt/evo/thsxw/cl1344_60_b16 || exit 1; cut -c1-300 probe/console.txt
echo "== b16, full size"; cut -c1-300 full/console.txt; cut -c1-900 full/run.txt; cut -c1-300 full/cost.txt; echo "pairs:"; tail -5 full/pairs.txt 2>/dev/null | cut -c1-400
echo "== b15, full size"; cd /mnt/evo/thsxw/cl1344_60_b15 || exit 1; tail -8 full/console.txt | cut -c1-300; tail -16 full/run.txt | cut -c1-600; echo "pairs:"; cut -c1-300 full/pairs_console.txt; tail -5 full/pairs.txt | cut -c1-400
echo "== chain on the real ledgers, made-up truth"; tail -30 /home/thsxw/cl1344_stops_a01/chain.txt | cut -c1-400
find /home/thsxw/cl1344_stops_a01/chain -maxdepth 6 \( -name 'HANDED_*' -o -name 'EXIT_2026*' -o -name 'START_2026*' -o -name 'JOINT_*' -o -name 'HOLD_*' \) -printf '%TT %f\n' | sort | cut -c1-120
echo "== mine"; ps -u thsxw -o pid=,etimes=,cputimes=,rss=,psr=,args= | grep -a "cl1344\|chain48\|rehearsal/" | grep -v "grep\|tmux" | cut -c1-150
