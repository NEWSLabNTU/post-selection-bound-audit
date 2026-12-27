nvidia-smi --query-gpu=index,uuid,pci.bus_id,name,mig.mode.current,memory.used,utilization.gpu --format=csv,noheader
# Read-only, small files only: are the new places still free, are the reused programs unchanged, how far is seed 07.
date -Is
R=/tmp3/thsxw_mtr_formal
echo "== new places"
for d in $R/mtr08_gpu1_20261219 $R/control/cl829-mtr-nuplan-s20261008-gpu1 $R/runs/cl829-mtr-nuplan-s20261008-a0002 $R/tmp-n08-a2 /home/thsxw/labdrive_home/mtr_formal/nuplan/20261008/a0002; do if test -e $d; then echo "PRESENT $d"; else echo "FREE $d"; fi; done
echo "== reused programs"
sha256sum $R/mtr0708_resume/package_r1/tools/auto_resume_142.py $R/mtr0708_resume/package_r1/tools/derive_resume.py $R/mtr0708_resume/package_r1/facts/FACTS_S07.json $R/mtr0708_resume/package_r1/entry_resume/*.py $R/nuplan_short_20261202_a/entry/train_entry.py $R/nuplan_short_20261202_a/entry/mtr_runtime.py
echo "== earlier attempt of seed 08"
sha256sum $R/control/cl829-mtr-nuplan-s20261008/*.json $R/control/cl829-mtr-nuplan-s20261008/*.py
stat -c '%n %s %y' $R/runs/cl829-mtr-nuplan-s20261008-a0001/checkpoints/* /home/thsxw/labdrive_home/mtr_formal/nuplan/20261008/*
stat -c '%n %s %y' $R/frozen/nuplan/order_20261008.jsonl $R/nuplan_short_20261202_a/bindings/membership_20261008.jsonl
echo "== seed 07"
O=$R/runs/cl829-mtr-nuplan-s20261007-a0001
tail -n 1 $O/runs/*/step_log_rank0.jsonl | cut -c1-120
stat -c '%y %n' $O/checkpoints/*.ckpt | tail -n 7
ls $O/runs/*/run_end_record.json 2>&1
tail -n 1 $R/mtr0708_resume/state_07/watch.log | cut -c1-260
/usr/bin/python3 --version; which setsid nohup ionice timeout
ps -u thsxw -o pid,lstart,args | grep -E "chain_mtr|auto_resume|waiter|launch_" | grep -v grep | cut -c1-200
date -Is
echo READ_02_DONE
