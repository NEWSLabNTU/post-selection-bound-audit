nvidia-smi --query-gpu=index,memory.used --format=csv,noheader
D=/mnt/evo/thsxw/cl1341_first_read_b13; OLD=/mnt/evo/thsxw/cl1341_first_read_b07
cd "$D" || exit 1
date '+%F %T'; uptime; free -m | sed -n 2p
cat probe/console.txt; ls probe/FINISHED 2>/dev/null
echo "== not right"; grep -H -A2 "^FAIL" probe/*.txt | cut -c1-420 | head -40
echo "== data of b07 and of b13"; for f in $OLD/probe/base/set/index/*.json; do cmp "$f" "probe/base/set/index/$(basename "$f")" || echo differs; done; ls probe/base/set/index | wc -l
echo "== programs of b07 against the delivered folder"; diff -rq $OLD/code /home/thsxw/mtr_womd_first_read_4/code && echo "code of b07 = code of mtr_womd_first_read_4"
echo "== programs of b13 against the delivered folder"; diff -rq code /home/thsxw/mtr_womd_first_read_4/code
echo "== rehearsal of b13 against b07"; diff -rq rehearsal $OLD/rehearsal
echo "== with and without"; cut -c1-420 probe/with_without.txt 2>/dev/null
echo "== one passes"; cut -c1-900 probe/one_passes.txt 2>/dev/null
echo "== the column"; grep "acts in\|failed=" probe/donor.txt
echo "== cores of my processes now"; for p in $(ps -u thsxw -o pid=,args= | grep -a "cl1341_first_read_b13\|rehearsal/" | grep -v grep | cut -c1-9 | head -12); do grep -H Cpus_allowed_list /proc/$p/status; done 2>/dev/null | cut -c1-90
