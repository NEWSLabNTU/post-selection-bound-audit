nvidia-smi --query-gpu=index,memory.free,utilization.gpu --format=csv,noheader
# CL475 (wave-2 run plan): read-only listing.  Nothing is moved, copied, written or deleted; no truth is read.
T=/home/thsxw/cl131/cl308_womd_noise_w1
P=/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python
TR=/home/thsxw/womd_training/cl213/restart_v2
date -Ins
echo "=== work/gates (name, bytes)"; ls -la --time-style=full-iso $T/work/gates | awk 'NR>1{print $6, $7, $5, $9}'
echo "=== passed flags"
$P -I - <<'PY'
import json, glob, os
for p in sorted(glob.glob('/home/thsxw/cl131/cl308_womd_noise_w1/work/gates/*.json')):
    try:
        d = json.load(open(p))
    except Exception as e:
        print(os.path.basename(p), 'unreadable', e); continue
    print(os.path.basename(p), 'passed=%s' % d.get('passed', '-'), 'gate=%s' % d.get('gate', '-'), 'seed=%s' % d.get('seed', '-'))
PY
sha256sum $T/work/gates/*.json $T/work/gates/*.jsonl
echo "=== work/status (name, bytes)"; ls -la $T/work/status | awk 'NR>1{print $5, $9}'
echo "=== STOP / YIELD"; ls $T/work/status | grep -E "^STOP|^YIELD" || echo none
echo "=== work top level"; ls -la $T/work; du -sb $T/work/ktest $T/work/data $T/work/smoke $T/work/rehearsal 2>/dev/null
ls $T/work/data; ls $T/ctl
echo "=== seed 20261008 training outputs"
ls -la --time-style=full-iso $TR/womd-s20261008-v2/configs/ $TR/womd-s20261008-v2/runtime/womd-s20261008-v2/checkpoints/ | grep -E "json|epoch=100|^/"
sha256sum $TR/womd-s20261008-v2/configs/womd-s20261008-v2.json $TR/womd-s20261008-v2/runtime/womd-s20261008-v2/checkpoints/epoch=100-*.ckpt 2>&1
for s in 20261006 20261007 20261008; do echo "lineage $s $(sha256sum $TR/womd-s$s-v2/runtime/womd-s$s-v2/RUN_LINEAGE.jsonl | cut -c1-64)"; done
cat $TR/womd-s20261008-v2/job/terminal.json | cut -c1-200; echo
echo "=== formal ledger roots"
ls -la /mnt/evo/thsxw/womd_eval/formal_v1/ | awk 'NR>1{print $9}'
ls -la /mnt/evo/thsxw/womd_eval/formal_v1/phase_b_s3/ | head -20
for d in /mnt/evo/thsxw/womd_eval/formal_v1/phase_b_s3/ledger_20261008 /mnt/evo/thsxw/womd_eval/formal_v1/phase_b_r3/ledger_20261008; do [ -d $d ] && { echo "--- $d"; ls $d | head -5; ls $d | wc -l; sha256sum $d/HEADER.json $d/INDEX.json $d/ACTION_IDENTITIES.jsonl; } || echo "absent $d"; done
$P -I - <<'PY'
import json, os
for d in ('/mnt/evo/thsxw/womd_eval/formal_v1/phase_b_s3/ledger_20261008', '/mnt/evo/thsxw/womd_eval/formal_v1/phase_b_r3/ledger_20261007'):
    p = os.path.join(d, 'HEADER.json')
    if os.path.exists(p):
        h = json.load(open(p))
        keep = {k: h.get(k) for k in ('seed', 'batch_size', 'store', 'matmul_precision', 'deterministic', 'cache_index_sha256', 'tools_sha256', 'device')}
        ck = h.get('checkpoint') or {}
        keep['checkpoint'] = {k: ck.get(k) for k in ('path', 'sha256', 'lineage_sha256', 'epoch', 'checkpoint_complete', 'state', 'console_counts')}
        print(d, json.dumps(keep, sort_keys=True))
PY
df -B1 /home | tail -1
echo === end
