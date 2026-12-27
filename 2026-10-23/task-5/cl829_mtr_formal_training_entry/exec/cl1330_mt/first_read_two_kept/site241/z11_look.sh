nvidia-smi --query-gpu=index,memory.used --format=csv,noheader
date '+%F %T'; uptime; free -g | sed -n 2p; df -BG --output=avail /home /mnt/evo | tr '\n' ' '; echo
B=/home/thsxw/cl1344_stops_a01
echo "== chain on the real ledgers, made-up truth"; tail -30 $B/chain.txt | cut -c1-600; tail -5 $B/console.txt | cut -c1-300
find $B/chain -maxdepth 6 \( -name 'HANDED_*' -o -name 'EXIT_*' -o -name 'START_*' -o -name 'JOINT_*' -o -name 'HOLD_*' \) -printf '%TT %f\n' | sort | cut -c1-120
for f in $(find $B/chain -maxdepth 6 \( -name 'EXIT_*' -o -name 'JOINT_step_*' \) | sort); do echo "-- $(basename $f)"; cut -c1-500 $f; echo; done
echo "== what the acceptance says: first and last line"; for f in $(find $B/chain -maxdepth 6 -name 'CHECK_*' | sort); do echo "-- $(basename $f)"; cut -c1-160 $f; echo; done
echo "== mine"; ps -u thsxw -o pid=,etimes=,cputimes=,rss=,psr=,args= | grep -a "cl1344\|chain48\|rehearsal/" | grep -v "grep\|tmux" | cut -c1-150
