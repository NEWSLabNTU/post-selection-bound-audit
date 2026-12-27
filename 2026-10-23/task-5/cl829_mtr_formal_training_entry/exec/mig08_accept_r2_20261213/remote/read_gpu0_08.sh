nvidia-smi -L
date -Is
nvidia-smi | sed -n 1,60p
echo "== MIG instances"; nvidia-smi mig -lgi 2>&1 | head -20; nvidia-smi mig -lci 2>&1 | head -20
echo "== persistence of the 08 run identity"; O=/tmp3/thsxw_mtr_formal/runs/cl829-mtr-nuplan-s20261008-a0001; cat $O/reservation.json; echo; cut -c1-600 $O/RUN_LINEAGE.jsonl; cut -c1-420 $O/runs/*/run_events.jsonl
ls -la /tmp3/thsxw_mtr_formal/control/cl829-mtr-nuplan-s20261008/controlled_stop.json 2>&1
cat /tmp3/thsxw_mtr_formal/control/cl829-mtr-nuplan-s20261008/RELEASE_RESUME_S08.json
echo "== processes on GPU0 by user"; for p in $(nvidia-smi --query-compute-apps=pid --format=csv,noheader); do ps -o user,pid,lstart,args -p $p | tail -1 | cut -c1-160; done
date -Is
