set -u
# CL268 stage 2 (step 5): nvidia-smi and GPU choice, deploy-v2 SHA check, stage-2 config (device filled), detached
# launch of ckptcheck -> run.  Writes only under /home/thsxw/cl131/cl268_trbias/stage2 and
# /mnt/evo/thsxw/womd_train/cl268_trbias/stage2 (both new).  No sealed quantity is read or printed here.
date -Iseconds; hostname
echo "=== nvidia-smi"; nvidia-smi
echo "=== compute apps"
nvidia-smi --query-compute-apps=gpu_uuid,pid,used_memory,process_name --format=csv,noheader,nounits
for p in $(nvidia-smi --query-compute-apps=pid --format=csv,noheader,nounits); do ps -o user=,pid=,etime=,comm= -p "$p"; done
H=/home/thsxw/cl131/cl268_trbias; V=$H/v2; S=$H/stage2
E=/mnt/evo/thsxw/womd_train/cl268_trbias; O=$E/stage2; LG=$O/logs
PY=/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python
avail=$(df -B1 --output=avail /mnt/evo | tail -1 | tr -d ' ')
echo "evo avail bytes $avail"
[ "$avail" -ge 75161927680 ] || { echo "STOP: /mnt/evo below 70 GiB"; exit 5; }
test -e $S && { echo "STOP: $S exists"; exit 3; }
test -e $O && { echo "STOP: $O exists"; exit 3; }
test -e $E/sealed && { echo "STOP: $E/sealed exists"; exit 3; }
test -f $E/open/inventory/INVENTORY.json || { echo "STOP: no stage-1 inventory"; exit 3; }
echo "=== deploy v2 SHA check"
cd $V || exit 3
cat > /dev/shm/cl268s2_expect.$$ <<'SUMS'
00ddbf7367f935c97ba439d2f36a9a82341636ab2982a99c7040cc7191f7af40  code/cl240_core.py
5ed1a8ced612c8a7ef084bb52cdd61ee7c212a1c4aae3bfa2472a72baf6616e8  code/cl243_core.py
97c93bf403e65397d1938591bb2b6a3fe36ab38d8d1b371629cdcd05decdb04c  code/cl244_core.py
4234d407a9d2a1a5632e5a5c21efb92f440e7ce5d563216a3a700adf1b65a4db  code/cl247_core.py
e1457b229ba90e058362e79421c04207270e4c36fcec9d8fe7c874f270171ec0  code/cl254_core.py
3a64d931162a7516dc5fbe8b340863501ee5ac13b2cc2335d3785e27376b6cf3  code/cl254_train.py
4056a9fd642b21e859f50723cd73364068d36a92720f36e451c4dd2116ada6b7  code/cl268_train_womd.py
3e41a2f89392c6337aabe4e249ed43521592ccbc88f399979346735604b42ad0  code/test_cl268.py
974ad5bd3337a06b3424d0dfb802f6e782ce6921bfbb3f7f36de7655f4030591  config_cl268.json
90499a4a5838441dbc867505fc8df46e5dada87a4d0e9a1e1b06c58de37dd8a7  deploy.tar
SUMS
sha256sum -c /dev/shm/cl268s2_expect.$$; ok=$?
: > /dev/shm/cl268s2_expect.$$
[ $ok -eq 0 ] || { echo "STOP: deploy v2 SHA mismatch"; exit 4; }
ls code/__pycache__ 2>/dev/null && { echo "STOP: unexpected __pycache__ in v2/code"; exit 4; }
echo "=== GPU choice"
choice=$($PY -B - <<'PY'
import subprocess
q = lambda a: [l.split(', ') for l in subprocess.run(['nvidia-smi'] + a, capture_output=True, text=True).stdout.strip().splitlines() if l.strip()]
gpus = q(['--query-gpu=index,uuid,memory.free,memory.total', '--format=csv,noheader,nounits'])
apps = q(['--query-compute-apps=gpu_uuid,pid', '--format=csv,noheader,nounits'])
busy = {a[0] for a in apps}
rows = [(int(g[0]), g[1], int(g[2]), int(g[3]), g[1] in busy) for g in gpus]
idle = [r for r in rows if not r[4]]
pick = None
if idle:
    pick = max(idle, key=lambda r: r[2]); why = 'idle'
else:
    ok = [r for r in rows if r[2] >= 8 * 1024]
    if ok:
        pick = max(ok, key=lambda r: r[2]); why = 'free>=8GiB'
for r in rows:
    print('# gpu index=%d uuid=%s free_mib=%d total_mib=%d has_compute_apps=%s' % r)
print('NONE' if pick is None else '%d %s %s %d' % (pick[0], pick[1], why, pick[2]))
PY
)
echo "$choice"
sel=$(echo "$choice" | grep -v '^#' | tail -1)
[ "$sel" = "NONE" ] && { echo "STOP: no GPU idle or with >= 8 GiB free"; exit 6; }
IDX=$(echo "$sel" | cut -d' ' -f1); UUID=$(echo "$sel" | cut -d' ' -f2)
echo "selected index $IDX uuid $UUID"
mkdir -p $S $LG
cd $S || exit 3
$PY -B - "$V/config_cl268.json" "$S/config_cl268_stage2.json" <<'PY'
import json, sys
cfg = json.load(open(sys.argv[1], encoding='utf-8'))
assert cfg['device'] is None
cfg['device'] = 'cuda:0'          # the one GPU made visible by CUDA_VISIBLE_DEVICES=<uuid>
open(sys.argv[2], 'w', encoding='utf-8', newline='\n').write(json.dumps(cfg, indent=1, sort_keys=True) + '\n')
PY
diff $V/config_cl268.json $S/config_cl268_stage2.json
sha256sum $S/config_cl268_stage2.json
echo "$IDX $UUID" > $S/GPU_SELECTED.txt
{ declare -p V S E O LG PY UUID | sed 's/^declare -[-a-z]* //'; cat <<'RUN'
cd $V/code
export CUDA_DEVICE_ORDER=PCI_BUS_ID CUDA_VISIBLE_DEVICES=$UUID CUBLAS_WORKSPACE_CONFIG=:4096:8 PYTHONHASHSEED=0
export PYTHONDONTWRITEBYTECODE=1 OMP_NUM_THREADS=4 MKL_NUM_THREADS=4 OPENBLAS_NUM_THREADS=4
date -Iseconds > $LG/ckptcheck.started
nice -n 19 ionice -c2 -n7 $PY -B cl268_train_womd.py ckptcheck --config $S/config_cl268_stage2.json --out $O/CKPT_CHECK.json < /dev/null > $LG/ckptcheck.stdout 2> $LG/ckptcheck.stderr; echo $? > $LG/ckptcheck.rc
date -Iseconds > $LG/ckptcheck.done
[ "$(cat $LG/ckptcheck.rc)" = "0" ] || exit 0
date -Iseconds > $LG/run.started
nice -n 19 ionice -c2 -n7 $PY -B cl268_train_womd.py run --config $S/config_cl268_stage2.json --index $E/open/inventory --out $O < /dev/null > $LG/run.stdout 2> $LG/run.stderr; echo $? > $LG/run.rc
date -Iseconds > $LG/run.done
RUN
} > $S/run_stage2.sh
sha256sum $S/run_stage2.sh
nohup setsid bash $S/run_stage2.sh > $LG/run_stage2.log 2>&1 < /dev/null &
echo "launched pgid-leader pid $!"
sleep 30
date -Iseconds
ls -la $LG
echo "ckptcheck rc: $(cat $LG/ckptcheck.rc 2>/dev/null)"
cat $LG/ckptcheck.stderr 2>/dev/null
nvidia-smi --query-compute-apps=gpu_uuid,pid,used_memory,process_name --format=csv,noheader,nounits
echo "=== end"
