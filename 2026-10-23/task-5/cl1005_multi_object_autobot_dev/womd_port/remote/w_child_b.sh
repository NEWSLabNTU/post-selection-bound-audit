W=/home/thsxw/cl131/cl1005_multiobj/womd; V=$W/v4; O=$W/rehearsal_v4_child_b
date -Is
[ -e $O ] && { echo "STOP: $O exists"; exit 3; }
[ -f $W/rehearsal_v4/full/root/RESULTS_DESCRIPTIVE.json ] || { echo "STOP: no full result"; exit 3; }
(cd $V && sha256sum rehearse/rehearse.py wmo_label.py wmo_pool.py wmo_child.py && tar -df deploy.tar && echo "code equals tar")
mkdir -m 700 $O && ln -s $W/rehearsal_v4/full $O/full
cat > $W/child_b.sh <<RUN
. $V/env.sh
cd $V
date -Iseconds
while :; do F=\$(nvidia-smi --query-gpu=memory.free --format=csv,noheader,nounits -i 0); [ "\$F" -ge 8192 ] && break; sleep 30; done
echo "\$(date -Iseconds) card free_mib=\$F"
ionice -c2 -n7 nice -n 19 python -B rehearse/rehearse.py $W/cfg_v4 $O child; echo "\$(date -Iseconds) child_b rc=\$?"
RUN
bash -n $W/child_b.sh || exit 4
nohup setsid bash $W/child_b.sh > $W/child_b.log 2>&1 < /dev/null &
sleep 20; cat $W/child_b.log
echo "== card, all"; nvidia-smi --query-compute-apps=pid,used_memory --format=csv,noheader -i 0 | while IFS=, read p m; do echo "$p $m $(ps -o user=,lstart=,args= -p $p | cut -c1-230)"; done
echo "=== end"
