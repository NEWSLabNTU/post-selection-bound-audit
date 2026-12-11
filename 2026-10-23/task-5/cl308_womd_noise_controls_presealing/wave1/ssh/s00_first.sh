nvidia-smi
date -u +%Y-%m-%dT%H:%M:%S.%NZ
# CL308 s00: first connection. Read-only status, resources and provenance; namespace no-op probes. Writes nothing.
echo "=== host"; hostname; date +'%Z %z'; cat /etc/timezone 2>/dev/null; readlink /etc/localtime; uname -r; nproc
cat /proc/loadavg; free -b | head -2
echo "=== disk"; df -B1 /home /mnt/evo
echo "=== gpu"; nvidia-smi --query-gpu=index,uuid,memory.total,memory.used,memory.free,utilization.gpu,compute_mode --format=csv,noheader
nvidia-smi --query-compute-apps=gpu_uuid,pid,used_memory,process_name --format=csv,noheader
echo "=== compute app owners"
for p in $(nvidia-smi --query-compute-apps=pid --format=csv,noheader); do ps -o pid=,user=,ni=,etimes=,args= -p "$p" | cut -c1-200; done
echo "=== cpu by user"; ps -eo user,pcpu --no-headers | awk '{a[$1]+=$2} END{for(u in a) printf "%s %.0f\n",u,a[u]}' | sort -k2 -nr | head -6
echo "=== own processes"; ps -u thsxw -o pid,ni,etimes,pcpu,args --no-headers | grep -vE 'sshd|bash --noprofile|ps -u|grep|cut' | cut -c1-200
echo "=== training 20261008 (read-only)"
D=/home/thsxw/womd_training/cl213/restart_v2/womd-s20261008-v2; R=$D/runtime/womd-s20261008-v2
ls -la "$D/job/terminal.json" 2>&1 | tail -1
ps -o pid,user,ni,etimes,pcpu,args -p 588710 | cut -c1-200
python3 - <<'PY'
import glob, os, datetime as dt
R = '/home/thsxw/womd_training/cl213/restart_v2/womd-s20261008-v2/runtime/womd-s20261008-v2/checkpoints'
ck = sorted((int(os.path.basename(p)[6:9]), os.path.getmtime(p)) for p in glob.glob(R + '/epoch=*.ckpt'))
print('checkpoints', len(ck))
for (e0, t0), (e1, t1) in list(zip(ck, ck[1:]))[-6:]:
    print('epoch %d end %s duration_min %.2f' % (e1, dt.datetime.fromtimestamp(t1).isoformat(timespec='seconds'), (t1 - t0) / 60))
PY
echo "=== CL286 stage"; tail -n 5 /home/thsxw/cl131/cl286_noise_controls_execution/stageB/gates/stage.rc 2>&1
echo "=== isolation probes"
command -v bwrap; bwrap --version 2>&1 | head -1; command -v unshare; command -v ionice; command -v nice
cat /proc/sys/kernel/unprivileged_userns_clone 2>&1; cat /proc/sys/user/max_user_namespaces 2>&1
cat /proc/sys/kernel/apparmor_restrict_unprivileged_userns 2>&1; cat /proc/sys/kernel/sched_autogroup_enabled 2>&1
unshare -Urm true; echo "unshare_noop_rc=$?"
bwrap --ro-bind / / --dev /dev --proc /proc true 2>&1 | head -2; echo "bwrap_noop_rc=${PIPESTATUS[0]}"
echo "=== task dir name check"; ls -d /home/thsxw/cl131/cl308* 2>&1 | head -3
echo "=== env python"; ls -la /mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python 2>&1
echo === end
