nvidia-smi --query-gpu=index,memory.free --format=csv,noheader
# read-only: the top-level fields of the seed-08 and seed-07 receipts beside the last checkpoints
cd /home/thsxw/labdrive_home/mtr_formal/nuplan
/home/thsxw/cl820/cl823/venv/bin/python -B - <<'EOF_P'
import hashlib, json
for p in ('20261007/epoch=040-b15404687ffde446a', '20261008/a0002/epoch=040-b6ed211df6bff4dea'):
    b = open(p + '.ckpt.replica.tensor_digests.json', 'rb').read()
    d = json.loads(b)
    print(p, hashlib.sha256(b).hexdigest(), json.dumps({k: v for k, v in d.items() if k != 'components'}, sort_keys=True)[:1200], len(d['components']))
    print({k: v for k, v in d['components'].items() if k in ('epoch', '"epoch"', '"global_step"', 'global_step', '"run_id"')})
EOF_P
echo SIDE_DONE
