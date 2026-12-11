#!/bin/bash
# CL999D steps 3-6 on 241: launch the main job detached (nohup, nice 19) and return. The job writes only under W.
# Stages, in order. Any failure writes job_stopped_at.txt and ends the job; nothing is retried or cleaned.
#   peak_cache  B3: estimated cache bytes (formal dev cache bytes x 4817/2915) must not exceed 1/10 of free space
#   cache       entry, split ho7b, approval records, protected safe keys, 4817 windows -> W/cache   (CPU, no GPU)
#   chk_cache   ho_check cache (A6), then its must-fail case (expected H5 digest with one hex digit changed)
#   chk_attrs   ho_check attrs (A7), then its must-fail case (the dev control cache)
#   ledger_s<k> for 20261006, 20261007, 20261008 in turn: GPU0 free memory read first; cl131.ledger on GPU0
#               (CUDA_VISIBLE_DEVICES=0), the formal checkpoint, batch 128, full, highest (the tool's own 10% check)
#   chk_ledgers ho_check ledgers (A8), then its must-fail case (checkpoint digests in swapped order)
#   end         du of each output dir, df /home
# Every command's stdout and stderr is masked for recording and vehicle-day ids; only its tail is kept.
set -u
export LC_ALL=C
W=/home/thsxw/cl999_ho7b_decision
J=$W/run
[ -e "$J" ] && { echo "STOP: main run dir exists"; exit 4; }
for d in cache ledger_s20261006 ledger_s20261007 ledger_s20261008; do [ -e "$W/$d" ] && { echo "STOP: $d exists"; exit 4; }; done
mkdir -p "$J" || exit 4
cat > "$J/job.sh" <<'JOB'
#!/bin/bash
set -u
export LC_ALL=C
W=/home/thsxw/cl999_ho7b_decision; C=$W/code; J=$W/run
R=/home/thsxw/cl999_heldout_build
PY=/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python
U=/mnt/evo/thsxw/unitraj_av2_v1/isolation/task_E_read_acceptance_v0_10/source/UniTraj_dea7c744_worker_patch
B=/home/thsxw/cl131
PP=$C:/home/thsxw/cl133/src/MetaDrive:/home/thsxw/cl133/src/ScenarioNet
H5SHA=41f9583d19493dbbbab084498001226ce43f0ee478759ecd2e585dc792653c3c
PROVSHA=132ea04f3bc3526c446599ae546defc31a5bb53a0211cb8723762deefc42e96a
MANSHA=f0e4b74dc1b6413456e050477a3d4462c5fa4ee5739e1c14b5b1ebe1ef35d0c8
mask() { sed -E -e 's/[0-9]{4}\.[0-9]{2}\.[0-9]{2}\.[0-9]{2}\.[0-9]{2}\.[0-9]{2}_veh-[0-9]+/<REC>/g' -e 's/[0-9]{4}\.[0-9]{2}\.[0-9]{2}_veh-[0-9]+/<DAY>/g'; }
mark() { echo "$(date '+%F %T') $1" >> "$J/markers.txt"; }
stop() { echo "$(date '+%F %T') $1" > "$J/job_stopped_at.txt"; mark "STOPPED at $1"; date '+%F %T' > "$J/job_end.txt"; exit 1; }
avail() { df -B1 --output=avail /home | tail -1 | tr -d ' '; }
mark "job start"; df -B1 /home > "$J/df_start.txt"
# peak_cache
DEVB=$(du -sb "$B/formal_s20261007/cache_v2" | cut -f1); EST=$(( DEVB * 4817 / 2915 )); AV=$(avail)
echo "dev cache bytes $DEVB; estimate for 4817 windows $EST; available $AV; one tenth $(( AV / 10 ))" > "$J/peak_cache.out"
[ "$EST" -le $(( AV / 10 )) ] || stop "peak_cache"
mark "cache start"
( cd "$C" && nice -n 19 env MPLCONFIGDIR="$W/work/mpl" CUDA_VISIBLE_DEVICES= PYTHONPATH="$PP" "$PY" -B "$C/ho7b_cache_entry.py" \
  --split ho7b --out "$W/cache" --window-list "$W/inputs/windows_ho7b.csv" --scene-manifest "$R/inputs/plan/manifest.json" \
  --scene-root "$R/scenes/scenarios" --provenance "$R/h5/provenance.jsonl" --h5 "$R/h5/0.h5" --h5-sha256 "$H5SHA" \
  --read-config "$C/autobot_read_config.json" --unitraj-root "$U" --provenance-base-dataset "$C/base_dataset_provenance_cl133.py" \
  --provenance-base-dataset-sha256 651d30308687b7a7b72e28f8a3cb97b4f3824d9132df71b1b8ce534dee0d3af7 \
  --safe-keys "$R/safe/safe_keys.json" --safe-keys-sha256 a81ef6cd1d039a3226ae01876f9b23e7370a0bc590e738239a1a39328062226c \
  --approval-draft "$W/approval/APPROVAL_RECORD_7B_DRAFT_v3.md" --approval-signed "$W/approval/APPROVAL_RECORD_7B_SIGNED.md" \
  --approval-draft-sha256 816d8a181895559d414bc02c273c9560529da8ec8d71855f975a89e69a49e11f \
  --approval-signed-sha256 14ecc30ad46600b984a77e89b26554b3bd3d8b1878e371c6709e08e9adb04e8a < /dev/null ) 2>&1 | mask | tail -n 30 > "$J/cache.out"
RC=${PIPESTATUS[0]}; echo "$RC" > "$J/cache.rc"; mark "cache end rc $RC"; [ "$RC" = 0 ] || stop "cache"
mark "chk_cache start"
"$PY" -I -B "$C/ho_check.py" cache "$W/cache" "$H5SHA" "$PROVSHA" "$MANSHA" > "$J/chk_cache.out" 2>&1; RC=$?
BAD=$(printf '%s' "$H5SHA" | awk '{ c=substr($0,1,1); print ((c=="0")?"1":"0") substr($0,2) }')
"$PY" -I -B "$C/ho_check.py" cache "$W/cache" "$BAD" "$PROVSHA" "$MANSHA" > "$J/chk_cache_mustfail.out" 2>&1; RF=$?
echo "check rc $RC; must-fail rc $RF" > "$J/chk_cache.rc"; mark "chk_cache end rc $RC must-fail rc $RF"
[ "$RC" = 0 ] && [ "$RF" != 0 ] || stop "chk_cache"
mark "chk_attrs start"
"$PY" -I -B "$C/ho_check.py" attrs "$W/cache" "$W/inputs/window_attributes.csv" > "$J/chk_attrs.out" 2>&1; RC=$?
"$PY" -I -B "$C/ho_check.py" attrs "$W/ctl/cache_dev20" "$W/inputs/window_attributes.csv" > "$J/chk_attrs_mustfail.out" 2>&1; RF=$?
echo "check rc $RC; must-fail rc $RF" > "$J/chk_attrs.rc"; mark "chk_attrs end rc $RC must-fail rc $RF"
[ "$RC" = 0 ] && [ "$RF" != 0 ] || stop "chk_attrs"
declare -A CK=([20261006]="epoch=100-b067089d59cd14d7d.ckpt 84e51bcd26bffdcfdac323cc730616cc30ebc6f924a8735a054c123b4d03ff70"
               [20261007]="epoch=100-b32f9d9371c094e85.ckpt e5faf007d0561a758a576470cc36f9aea449e542ca6fd2e936f1ef8b85498645"
               [20261008]="epoch=100-b64f61b32ff894cdf.ckpt 2fc343be2b50b54e1aac531ae2f2a9a3f867eb2f3f8312ed531000f6ee39d381")
for s in 20261006 20261007 20261008; do
  set -- ${CK[$s]}
  nvidia-smi -i 0 --query-gpu=index,utilization.gpu,memory.used,memory.free,memory.total --format=csv,noheader > "$J/gpu0_before_$s.txt" 2>&1
  mark "ledger_$s start"
  ( cd "$C" && nice -n 19 env CUDA_VISIBLE_DEVICES=0 CUBLAS_WORKSPACE_CONFIG=:4096:8 PYTHONPATH="$C" MPLCONFIGDIR="$W/work/mpl" \
    "$PY" -B -m cl131.ledger --cache "$W/cache" --out "$W/ledger_s$s" --unitraj-root "$U" --bound-json bound_seed2.json \
    --checkpoint "$B/formal_s$s/ckpt/$1" --checkpoint-sha256 "$2" --device cuda:0 --matmul-precision highest \
    --batch-size 128 --store full < /dev/null ) 2>&1 | mask | tail -n 8 > "$J/ledger_$s.out"
  RC=${PIPESTATUS[0]}; echo "$RC" > "$J/ledger_$s.rc"; mark "ledger_$s end rc $RC"; [ "$RC" = 0 ] || stop "ledger_$s"
done
mark "chk_ledgers start"
"$PY" -I -B "$C/ho_check.py" ledgers "$W/cache" "$W/ledger_s20261006" "$W/ledger_s20261007" "$W/ledger_s20261008" -- \
  84e51bcd26bffdcfdac323cc730616cc30ebc6f924a8735a054c123b4d03ff70 e5faf007d0561a758a576470cc36f9aea449e542ca6fd2e936f1ef8b85498645 \
  2fc343be2b50b54e1aac531ae2f2a9a3f867eb2f3f8312ed531000f6ee39d381 > "$J/chk_ledgers.out" 2>&1; RC=$?
"$PY" -I -B "$C/ho_check.py" ledgers "$W/cache" "$W/ledger_s20261006" "$W/ledger_s20261007" "$W/ledger_s20261008" -- \
  e5faf007d0561a758a576470cc36f9aea449e542ca6fd2e936f1ef8b85498645 84e51bcd26bffdcfdac323cc730616cc30ebc6f924a8735a054c123b4d03ff70 \
  2fc343be2b50b54e1aac531ae2f2a9a3f867eb2f3f8312ed531000f6ee39d381 > "$J/chk_ledgers_mustfail.out" 2>&1; RF=$?
echo "check rc $RC; must-fail rc $RF" > "$J/chk_ledgers.rc"; mark "chk_ledgers end rc $RC must-fail rc $RF"
[ "$RC" = 0 ] && [ "$RF" != 0 ] || stop "chk_ledgers"
{ for d in cache ledger_s20261006 ledger_s20261007 ledger_s20261008 inputs transfer ctl code approval; do echo "bytes $d $(du -sb "$W/$d" | cut -f1)"; done
  echo "bytes W $(du -sb "$W" | cut -f1)"; df -B1 /home; } > "$J/end.out" 2>&1
mark "job end"; date '+%F %T' > "$J/job_end.txt"
JOB
chmod 700 "$J/job.sh"
echo "job file sha256 $(sha256sum "$J/job.sh" | cut -c1-64)"
cd "$J" && nohup setsid bash "$J/job.sh" > "$J/job.nohup" 2>&1 < /dev/null &
echo "launched $(date '+%F %T')"
