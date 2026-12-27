nvidia-smi --query-gpu=index,memory.used --format=csv,noheader
date '+%F %T'; uptime; free -g | sed -n 2p; df -BG --output=avail /home /mnt/evo | tr '\n' ' '; echo
B=/home/thsxw/cl1344_stops_a01; A=$B/chain/root/admin
echo "== when each record was sealed (arm and time of the file), per seed"
for s in 6 7 8; do echo "-- 2026100$s"; find $B/chain/root/records_2026100$s -type f -printf '%TH:%TM:%.4TS %s %f\n' 2>/dev/null | sort | cut -c1-70 | tr '\n' ';'; echo; done
echo "== steps"; find $B/chain -maxdepth 6 \( -name 'HANDED_*' -o -name 'EXIT_*' -o -name 'START_*' -o -name 'JOINT*' -o -name 'HOLD_*' -o -name 'STATE_*' \) -printf '%TT %f\n' | sort | cut -c1-120
for f in $(find $B/chain -maxdepth 6 -name 'EXIT_20261008*' -o -maxdepth 6 -name 'EXIT_joint*' | sort); do echo "-- $(basename $f)"; cut -c1-500 $f; echo; done
echo "== joint folder"; find $B/chain/root/joint -maxdepth 2 -type f -printf '%TT %s %f\n' 2>/dev/null | sort | cut -c1-120
for f in $(find $B/chain -maxdepth 6 -name 'CHECK_*' | sort); do echo "-- $(basename $f)"; cut -c1-160 $f; echo; done
echo "== what the chain script says"; tail -12 $B/chain.txt | cut -c1-500; tail -4 $B/console.txt | cut -c1-300
echo "== mine"; ps -u thsxw -o pid=,stat=,etimes=,cputimes=,rss=,psr=,wchan:20=,args= | grep -a "cl1344\|chain48\|rehearsal/" | grep -v "grep\|tmux" | cut -c1-170
for p in $(ps -u thsxw -o pid=,args= | grep -a "cl1344_stops_a01/code" | grep -v "grep\|tmux" | sed 's/^ *//' | cut -d' ' -f1); do echo "pid $p $(grep -a 'read_bytes\|rchar' /proc/$p/io | tr '\n' ' ')"; done
