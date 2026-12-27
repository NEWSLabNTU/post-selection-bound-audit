set -u
# CL1017-07 read-only check on 139 of the seed-07 runtime that the 133 work will copy. No writes, no launches, no signals.
date -Iseconds
R=/var/tmp/thsxw_mtr_womd07_139_20261210
cd "$R" || exit 3
echo == digests
sha256sum config_s07_a0008.json production_s07.py run_s07.sh "epoch=040-bc707b8aed7014791.ckpt.replica.tensor_digests.json" shared/code/derived/womd_throughput_gpu0.py full_inputs/INPUT.json full_inputs/SELECTION.json full_inputs/BUILD_RECEIPT.json FULL_INPUTS_VERIFIED.json 2>&1
echo == env tar
stat -c '%s %y' environment.tar; sha256sum environment.tar
echo == launch code recorded by the formal run
python3 - <<'PY'
import json
d = json.load(open('production/formal/RUN_IDENTITY.json'))
print('LAUNCH_CODE', json.dumps(d['launch_code'], sort_keys=True))
print('MODEL_RUN_CONFIG', d['model']['run_config_sha256'], 'CKPT', d['model']['checkpoint_sha256'])
PY
echo == formal shard layout
ls production/formal/w | head -3; ls production/formal/w | wc -l
head -c 300 production/formal/LEDGER.jsonl; echo
echo == certificate state
tail -n 3 production.log
echo == gpu
nvidia-smi --query-gpu=index,uuid,memory.used,memory.free,utilization.gpu --format=csv,noheader
echo == ssh 139 to 133
timeout 15 ssh -o BatchMode=yes -o ConnectTimeout=8 thsxw@10.4.42.133 'echo SSH139_TO_133_OK' 2>&1 | tail -1
echo CL1017_07_139_END
