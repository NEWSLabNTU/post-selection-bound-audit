from pathlib import Path
p = Path('site241/z01_start.part'); t = p.read_bytes().decode('utf-8')
a = 'nice -n 19 $P -B -s rehearsal/one_passes45.py run $B 5858 > full/run.txt'
assert t.count(a) == 1 and 'cost49' not in t
t = t.replace(a, 'mkdir full/cost; nice -n 19 $P -B -s rehearsal/cost49.py $PWD/full/cost 5858 > full/cost.txt 2>&1; echo "cost rc $? $(date +%T)"\n' + a)
p.write_bytes(t.encode('utf-8'))
Path('site241/z02_look.sh').write_bytes('''nvidia-smi --query-gpu=index,memory.used --format=csv,noheader
date '+%F %T'; uptime; free -g | sed -n 2p; df -BG --output=avail /home /mnt/evo | tr '\\n' ' '
D=/mnt/evo/thsxw/cl1344_60_b15; OLD=/mnt/evo/thsxw/cl1344_60_b14
cd "$D" || exit 1
echo; echo "== 60 windows"; cut -c1-230 probe/console.txt; ls probe/FINISHED 2>/dev/null
echo "== not right"; grep -H -A2 "^FAIL" probe/*.txt | grep -v "with_without_itself" | cut -c1-420 | head -40
echo "== the made-up data of b14 and b15"; for f in $OLD/probe/base/set/index/*.json; do cmp "$f" "probe/base/set/index/$(basename "$f")" || echo differs; done; ls probe/base/set/index | wc -l
echo "== programs against b14"; diff -rq code $OLD/code
echo "== with and without"; cut -c1-300 probe/with_without.txt probe/with_without_dress.txt probe/with_without_spoiled.txt 2>/dev/null | tail -40
echo "== the two records"; tail -4 probe/kept.txt | cut -c1-300
echo "== full"; cut -c1-300 full/console.txt; cat full/cost.txt 2>/dev/null; tail -14 full/run.txt 2>/dev/null | cut -c1-500
echo "== the version before"; cut -c1-300 /home/thsxw/cl1344_full_a01/full/console.txt; tail -12 /home/thsxw/cl1344_full_a01/full/run.txt 2>/dev/null | cut -c1-500
echo "== real ledgers"; cd /home/thsxw/cl1344_stops_a01; cut -c1-300 console.txt | tail -5; cut -c1-300 chain.txt | tail -12; grep -v " window " many.txt | tail -6 | cut -c1-300; ls
echo "== mine"; ps -u thsxw -o pid=,etimes=,cputimes=,rss=,psr=,args= | grep -a "cl1344\\|many48\\|chain48\\|rehearsal/" | grep -v "grep\\|tmux" | cut -c1-150
'''.encode())
