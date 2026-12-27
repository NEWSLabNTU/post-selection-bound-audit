nvidia-smi --query-gpu=index,memory.used --format=csv,noheader
date '+%F %T'; uptime; free -g | sed -n 2p; df -BG --output=avail /home /mnt/evo | tr '\n' ' '; echo
D=/mnt/evo/thsxw/cl1344_60_b15; A=/home/thsxw/cl1344_full_a01/full
cd "$D" || exit 1
echo "== full, this version"; cut -c1-300 full/console.txt; cut -c1-900 full/run.txt
echo "== full, the version before"; grep -v "^ok" $A/run.txt | cut -c1-900
echo "== memory and time, before and now"; for r in run_01 run_02; do echo "$r"; cut -c1-300 $A/base/$r/measured.txt | tail -20; done
echo "== records of 06, bytes"; for r in run_01 run_02; do find $A/base/$r/root -maxdepth 4 -type f -name 'F_*' -printf '%s %P\n' | sort -k2 | cut -c1-120; done
echo "== pairs"; cut -c1-300 full/pairs_console.txt; cut -c1-400 full/pairs.txt
echo "== chain on the real ledgers, made-up truth"; cut -c1-400 /home/thsxw/cl1344_stops_a01/chain.txt | tail -14
find /home/thsxw/cl1344_stops_a01/chain -maxdepth 6 \( -name 'HANDED_*' -o -name 'EXIT_2026*' -o -name 'START_2026*' -o -name 'JOINT_*' -o -name 'HOLD_*' \) -printf '%TT %f\n' | sort | cut -c1-120
echo "== mine"; ps -u thsxw -o pid=,etimes=,cputimes=,rss=,psr=,args= | grep -a "cl1344\|chain48\|rehearsal/" | grep -v "grep\|tmux" | cut -c1-150
