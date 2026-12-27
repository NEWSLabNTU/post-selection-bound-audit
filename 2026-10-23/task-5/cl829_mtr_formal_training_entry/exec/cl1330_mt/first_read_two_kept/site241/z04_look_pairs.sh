nvidia-smi --query-gpu=index,memory.used --format=csv,noheader
date '+%F %T'; uptime; free -g | sed -n 2p; df -BG --output=avail /home /mnt/evo | tr '\n' ' '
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
echo "== mine"; ps -u thsxw -o pid=,etimes=,cputimes=,rss=,psr=,args= | grep -a "cl1344\|many48\|chain48\|rehearsal/" | grep -v "grep\|tmux" | cut -c1-150
echo "== the label-free pass of the stops chain"; cd /home/thsxw/cl1344_stops_a01/chain && find . -maxdepth 6 -name '*prelabel_2026100*' -newermt 2026-12-25 -printf '%TT %s %p\n' | sort | cut -c1-140 | tail -14; find . -maxdepth 6 -name 'PRELABEL_2026100?.json' -printf '%TT %p\n'; find . -maxdepth 6 -name 'HANDED_*' -printf '%TT %p\n'; find . -maxdepth 6 -name 'ALIVE_*' -printf '%TT %p\n'
echo "== pairs"
D=/mnt/evo/thsxw/cl1344_60_b15; A=/home/thsxw/cl1344_full_a01/full/base
cd "$D" || exit 1
[ ! -e full/pairs.sh ] || exit 1
cat > full/pairs.sh <<'RUN'
#!/bin/bash
# made-up data only, reads two finished full-size runs, nice 19: the version before and this one, record by record
cd "$1"
taskset -pc 9,10,12,13,14,19,20,23 $$ > /dev/null
export OPENBLAS_NUM_THREADS=1 PYTHONUTF8=1 PYTHONDONTWRITEBYTECODE=1
until [ -e full/FINISHED ]; do sleep 30; done
ls "$2"; du -sm "$2"/run_*/root | tr '\n' ' '; echo
nice -n 19 /mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python -B -s rehearsal/with_without50.py "$2" "$2" run_02=run_01 > full/pairs.txt 2>&1; echo "pairs rc $? $(tail -1 full/pairs.txt) $(date +%T)"
RUN
tmux -L cl1345b15 new-session -d -s pairs "bash full/pairs.sh $D $A 2>&1 | tee full/pairs_console.txt"
sleep 2; tmux -L cl1345b15 ls
