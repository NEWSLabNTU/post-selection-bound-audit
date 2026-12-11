# CL447 read 5 (read-only, no files written): AutoBot gate plan/report; record counts of AutoBot train roots; systemd user scope availability.
P=/mnt/disk1/thsxw/unitraj_av2_v1
nvidia-smi --query-gpu=index,memory.used --format=csv,noheader
G=$P/data/h5/train-s02-batch-0001-autobot-sample-gate-recovery-v0-12
ls -la $G $G/* 2>&1 | head -30
echo "=== gate checker_plan"; find $G -maxdepth 2 -name checker_plan.json -exec cat {} \; ; echo
echo "=== gate report keys"; find $G -maxdepth 2 -name gate_report.json -exec python3 -c "import json,sys; d=json.load(open(sys.argv[1])); print({k:d[k] for k in d if k not in ('checker','limits')}); c=d.get('checker') or {}; print({k:c.get(k) for k in ('status','targets_expected','targets_actual','scene_sdc_mappings_passed','expected_ego_training_targets_present','a_sha256','sample_sha256')})" {} \;
PY=$P/env/miniforge3/envs/unitraj_cu128/bin/python
echo "=== AutoBot root counts"
"$PY" -B -I - <<'PYEOF'
import pickle, os, json
P='/mnt/disk1/thsxw/unitraj_av2_v1'
tot={'h5':0,'trainorder':0}
for kind, base in (('h5', P+'/data/h5'), ('trainorder', P+'/data/h5_trainorder')):
    for name in sorted(os.listdir(base)):
        if not name.startswith('train-s02-batch-') or 'sample' in name: continue
        fl = os.path.join(base, name, 'file_list.pkl')
        n = len(pickle.load(open(fl, 'rb')))
        prov = os.path.join(base, name, 'provenance.jsonl')
        np_ = sum(1 for _ in open(prov)) if os.path.exists(prov) else None
        print(kind, name, n, np_)
        if kind=='trainorder' or name in ():
            tot[kind] += n
print('trainorder total', tot['trainorder'])
PYEOF
echo "=== systemd-run"; systemd-run --version | head -1; cat /proc/sys/kernel/unprivileged_userns_clone 2>&1; cat /sys/kernel/security/lsm 2>&1; ls /run/user/$(id -u) 2>&1 | head
