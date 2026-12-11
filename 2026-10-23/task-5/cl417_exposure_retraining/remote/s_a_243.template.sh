nvidia-smi
echo "=== host/time"; date -Iseconds; hostname; uptime
echo "=== gpu compute apps with owners"
nvidia-smi --query-compute-apps=pid,used_memory,process_name --format=csv,noheader | while IFS=, read pid mem name; do pid=$(echo $pid); echo "$pid|$mem|$name|owner=$(stat -c %U /proc/$pid 2>/dev/null || echo unknown)|etime=$(ps -o etime= -p $pid 2>/dev/null)"; done
echo "=== P6 finals (backup dir)"
B=/mnt/disk1/thsxw/unitraj_av2_v1/backup/nuplan_formal_ckpt_2026-11-17
ls -ld /mnt/disk1/thsxw/unitraj_av2_v1/backup $B $B/s2026100? $B/s2026100?/checkpoints_all
(cd $B && sha256sum SHA256SUMS.txt && sha256sum -c SHA256SUMS.txt; echo "finals_check_rc=$?")
stat -c '%A %s %n' $B/README.md $B/SHA256SUMS.txt $B/s2026100?/RUN_LINEAGE.jsonl $B/s2026100?/epoch=100-*.ckpt
echo "writable_items_under_backup=$(find $B -perm /222 | wc -l)"
echo "=== P6 intermediates (300, from local lineage)"
python3 - "$B" <<'PYI'
import hashlib, os, sys
B = sys.argv[1]
exp = [l.split() for l in """__INTER__""".strip().splitlines()]
bad = 0; n = 0; ro = 0; counts = {}
for seed, sha, size, name in exp:
    p = os.path.join(B, 's' + seed, 'checkpoints_all', name)
    n += 1
    try:
        st = os.stat(p)
        h = hashlib.sha256(open(p, 'rb').read()).hexdigest()
        ok = (h == sha and st.st_size == int(size))
        ro += (st.st_mode & 0o222) == 0
    except OSError as e:
        ok = False
    bad += not ok
    counts[seed] = counts.get(seed, 0) + ok
    if not ok: print('BAD', seed, name)
for seed in sorted(counts):
    d = os.path.join(B, 's' + seed, 'checkpoints_all')
    print('seed', seed, 'ok', counts[seed], '/ 100; files in dir', len(os.listdir(d)))
print('intermediates checked', n, 'bad', bad, 'readonly', ro)
PYI
echo "=== original seed-1 runtime tree (243) perms"
ls -ld /mnt/disk1/thsxw/unitraj_av2_v1/runtime/task_CL107_formal_v3 /mnt/disk1/thsxw/unitraj_av2_v1/runtime/task_CL107_formal_v3/formal-s20261006-v3 2>&1
echo "=== P3 training roots"
H=/mnt/disk1/thsxw/unitraj_av2_v1/data/h5_trainorder
ls -la $H | head -30
for d in $H/*/; do echo "-- $d"; ls -la "$d"; done
(cd $H && sha256sum */file_list.pkl)
echo "=== mounts / space"
df -B1 /mnt/disk1 /home /tmp
findmnt -T /mnt/disk1/thsxw/unitraj_av2_v1/data/h5_trainorder -o TARGET,SOURCE,FSTYPE,OPTIONS
findmnt -T /home/thsxw -o TARGET,SOURCE,FSTYPE,OPTIONS
quota -s 2>&1 | head -5
du -sh /home/thsxw 2>/dev/null | tail -1
echo "=== env"
PY=/mnt/disk1/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python
ls -la $PY
CUDA_VISIBLE_DEVICES= $PY -c "import sys,torch,numpy,h5py,pytorch_lightning as pl; print(sys.version.split()[0], torch.__version__, torch.version.cuda, torch.backends.cudnn.version(), numpy.__version__, h5py.__version__, pl.__version__)"
nproc; free -g | head -2
echo "=== seed-1 deploy (CL107) on 243"
C=/mnt/disk1/thsxw/unitraj_av2_v1/code/task_CL107_formal_v3
ls -la $C | head -60
sha256sum $C/job_payload.json $C/job.json 2>&1
ls -la /mnt/disk1/thsxw/unitraj_av2_v1/ /mnt/disk1/thsxw/unitraj_av2_v1/code /mnt/disk1/thsxw/unitraj_av2_v1/runtime 2>&1 | head -80
ls -ld /mnt/disk1/thsxw/unitraj_av2_v1/isolation/task_E_read_acceptance_v0_10/source/UniTraj_dea7c744_worker_patch 2>&1
echo "=== provenance / scene manifests (names only; confirmation/sealed pruned)"
find /mnt/disk1/thsxw/unitraj_av2_v1 -maxdepth 7 \( -ipath '*confirm*' -o -ipath '*sealed*' -o -path '*/backup' -o -path '*/env' -o -path '*/repos' \) -prune -o \( -name 'provenance.jsonl' -o -name '*scene_manifest*.json' -o -name 'FREEZE_EQUIVALENCE_ADDENDUM*' -o -name 'frozen_h_manifest*' \) -print 2>/dev/null | head -120
date -Iseconds
