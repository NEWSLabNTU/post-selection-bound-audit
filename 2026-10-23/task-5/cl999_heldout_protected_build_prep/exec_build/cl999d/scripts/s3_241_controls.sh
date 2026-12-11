#!/bin/bash
# CL999D step 2 on 241: launch the control job detached (nohup, nice 19) and return. The job writes only under
# W/ctl. Order:
#   neg_a  entry, split ho7b, the draft approval digest given with one hex digit changed      -> must be REFUSED
#   neg_b  entry, split ho7b, a copy of the signed record with its first byte changed          -> must be REFUSED
#   neg_c  entry, split dev, 21 window ids against the 20 control keys                         -> must be REFUSED
#   pos    entry, split dev, first 20 dev windows with their 20 keys                           -> BUILT
#   ctl_check cache (A3); GPU0 free memory; cl131.ledger on the control cache with the 20261007 checkpoint, GPU0
#   (CUDA_VISIBLE_DEVICES=0), batch 128, full, highest; ctl_check ledger (A4).
# Each command's stdout and stderr is masked (recording and vehicle-day ids) and only its tail is kept.
set -u
export LC_ALL=C
W=/home/thsxw/cl999_ho7b_decision
J=$W/ctl/run
[ -e "$J" ] && { echo "STOP: control run dir exists"; exit 4; }
mkdir -p "$J" || exit 4
cat > "$J/job.sh" <<'JOB'
#!/bin/bash
set -u
export LC_ALL=C
W=/home/thsxw/cl999_ho7b_decision; C=$W/code; J=$W/ctl/run
PY=/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python
D=/mnt/evo/thsxw/unitraj_av2_v1/data/dev_cl133
U=/mnt/evo/thsxw/unitraj_av2_v1/isolation/task_E_read_acceptance_v0_10/source/UniTraj_dea7c744_worker_patch
F7=/home/thsxw/cl131/formal_s20261007
PP=$C:/home/thsxw/cl133/src/MetaDrive:/home/thsxw/cl133/src/ScenarioNet
mask() { sed -E -e 's/[0-9]{4}\.[0-9]{2}\.[0-9]{2}\.[0-9]{2}\.[0-9]{2}\.[0-9]{2}_veh-[0-9]+/<REC>/g' -e 's/[0-9]{4}\.[0-9]{2}\.[0-9]{2}_veh-[0-9]+/<DAY>/g'; }
mark() { echo "$(date '+%F %T') $1" >> "$J/markers.txt"; }
COMMON=(--window-list "$D/code/task_CL75_h5_serial_v4/inputs/dev_targets_ego.csv.gz"
  --scene-manifest "$D/code/task_CL75_h5_serial_v4/inputs/dev_scene_manifest.json"
  --scene-root "$D/data/scenarionet/task_D_dev_anchors_2026-10-23_v1/scenarios"
  --provenance "$D/h5_b1/provenance.jsonl" --h5 "$D/h5_b1/0.h5"
  --h5-sha256 ab698b23ecddc4420488e6f5a345eb6dde27cabe2aa3814a0feb6765df0134fa
  --read-config "$C/autobot_read_config.json" --unitraj-root "$U"
  --provenance-base-dataset "$C/base_dataset_provenance_cl133.py"
  --provenance-base-dataset-sha256 651d30308687b7a7b72e28f8a3cb97b4f3824d9132df71b1b8ce534dee0d3af7
  --safe-keys "$W/inputs/dev_ctl_safe_keys.json"
  --safe-keys-sha256 4e321fc31dd163e7112824c290dc8e05ae3cb8a307cfce1be3ce0e007553818e)
APP=(--approval-draft "$W/approval/APPROVAL_RECORD_7B_DRAFT_v3.md" --approval-signed "$W/approval/APPROVAL_RECORD_7B_SIGNED.md")
entry() { local name=$1; shift; mark "$name start"
  ( cd "$C" && nice -n 19 env MPLCONFIGDIR="$W/work/mpl" CUDA_VISIBLE_DEVICES= PYTHONPATH="$PP" "$PY" -B "$C/ho7b_cache_entry.py" "$@" ) 2>&1 | mask | tail -n 30 > "$J/$name.out"
  echo "${PIPESTATUS[0]}" > "$J/$name.rc"; mark "$name end rc $(cat "$J/$name.rc")"; }
entry neg_a --split ho7b --out "$W/ctl/neg_a" "${COMMON[@]}" --first 20 "${APP[@]}" \
  --approval-draft-sha256 916d8a181895559d414bc02c273c9560529da8ec8d71855f975a89e69a49e11f \
  --approval-signed-sha256 14ecc30ad46600b984a77e89b26554b3bd3d8b1878e371c6709e08e9adb04e8a
S=$W/approval/APPROVAL_RECORD_7B_SIGNED.md; NB=$W/ctl/neg_b_signed_copy.md
{ printf 'X'; tail -c +2 "$S"; } > "$NB"
echo "neg_b copy: first byte of original $(head -c 1 "$S" | od -An -c | tr -d ' '), copy $(head -c 1 "$NB"), sizes $(stat -c %s "$S") $(stat -c %s "$NB"), digest $(sha256sum "$NB" | cut -c1-64)" > "$J/neg_b_copy.txt"
entry neg_b --split ho7b --out "$W/ctl/neg_b" "${COMMON[@]}" --first 20 --approval-draft "$W/approval/APPROVAL_RECORD_7B_DRAFT_v3.md" \
  --approval-signed "$NB" --approval-draft-sha256 816d8a181895559d414bc02c273c9560529da8ec8d71855f975a89e69a49e11f \
  --approval-signed-sha256 14ecc30ad46600b984a77e89b26554b3bd3d8b1878e371c6709e08e9adb04e8a
entry neg_c --split dev --out "$W/ctl/neg_c" "${COMMON[@]}" --windows "$W/inputs/dev_ctl_plus_one.txt"
for n in neg_a neg_b neg_c; do echo "$n output dir exists after: $([ -e "$W/ctl/$n" ] && echo yes || echo no)" >> "$J/neg_dirs.txt"; done
entry pos --split dev --out "$W/ctl/cache_dev20" "${COMMON[@]}" --first 20
mark "ctl_check cache start"
"$PY" -I -B "$C/ctl_check.py" cache "$W/ctl/cache_dev20" "$F7/cache_v2" 20 > "$J/check_cache.out" 2>&1; echo $? > "$J/check_cache.rc"
mark "ctl_check cache end rc $(cat "$J/check_cache.rc")"
nvidia-smi -i 0 --query-gpu=index,utilization.gpu,memory.used,memory.free,memory.total --format=csv,noheader > "$J/gpu0_before_ledger.txt" 2>&1
mark "ledger start"
( cd "$C" && nice -n 19 env CUDA_VISIBLE_DEVICES=0 CUBLAS_WORKSPACE_CONFIG=:4096:8 PYTHONPATH="$C" MPLCONFIGDIR="$W/work/mpl" \
  "$PY" -B -m cl131.ledger --cache "$W/ctl/cache_dev20" --out "$W/ctl/ledger_dev20_s20261007" --unitraj-root "$U" \
  --bound-json bound_seed2.json --checkpoint "$F7/ckpt/epoch=100-b32f9d9371c094e85.ckpt" \
  --checkpoint-sha256 e5faf007d0561a758a576470cc36f9aea449e542ca6fd2e936f1ef8b85498645 --device cuda:0 \
  --matmul-precision highest --batch-size 128 --store full < /dev/null ) 2>&1 | mask | tail -n 8 > "$J/ledger.out"
echo "${PIPESTATUS[0]}" > "$J/ledger.rc"; mark "ledger end rc $(cat "$J/ledger.rc")"
"$PY" -I -B "$C/ctl_check.py" ledger "$W/ctl/ledger_dev20_s20261007" "$F7/ledger" /home/thsxw/cl131/formal_s20261006/ledger > "$J/check_ledger.out" 2>&1
echo $? > "$J/check_ledger.rc"; mark "ctl_check ledger end rc $(cat "$J/check_ledger.rc")"
date '+%F %T' > "$J/job_end.txt"
JOB
chmod 700 "$J/job.sh"
echo "job file sha256 $(sha256sum "$J/job.sh" | cut -c1-64)"
cd "$J" && nohup setsid bash "$J/job.sh" > "$J/job.nohup" 2>&1 < /dev/null &
sleep 2
echo "launched $(date '+%F %T'); job pid file: $(pgrep -u "$(id -u)" -f "$J/job.sh" | head -1)"
