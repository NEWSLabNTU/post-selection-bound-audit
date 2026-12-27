W=/home/thsxw/cl131/cl1005_multiobj/womd
cd $W || exit 1
date -Is
echo "== big pid samples"; grep -w 390695 chain_v4.mem | head -5; grep -w 390695 chain_v4.mem | tail -3
ps -o pid,user,lstart,etime,cmd -p 390695 | cut -c1-250
echo "== card now"; nvidia-smi --query-compute-apps=pid,used_memory --format=csv,noheader
echo "== mem samples 18:59-19:02"; head -3 chain_v4.mem; tail -60 chain_v4.mem
echo "== stderr files"; find tmp v4 rehearsal_v4 free_v4 -newermt '2026-12-12 18:57' -type f \( -iname '*err*' -o -iname '*.log' -o -iname '*.txt' \) | head -30
for f in $(find tmp rehearsal_v4 -newermt '2026-12-12 18:57' -type f \( -iname '*err*' -o -iname '*child*' \) | head -10); do echo "--- $f"; tail -c 1800 $f; done
