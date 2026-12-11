# CL526 section 2: rebuild initial weights with diag_init.py, nocuda, CPU. Part B. Plain shell; no inline program.
# Writes only under /home/thsxw/cl417_exposure/rebuild_cl526_01 (new). No data set, no forward pass, no signal. M_X is only read.
nvidia-smi --query-gpu=index,pci.bus_id,memory.used,utilization.gpu --format=csv,noheader || { echo "RESULT_ERROR nvidia-smi"; exit 20; }
set -u
set -C
export LC_ALL=C
OUT=/home/thsxw/cl417_exposure/rebuild_cl526_01
PY=/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python
JOB=3011940
ENTRY=3012027
MXRUN=/home/thsxw/cl417_exposure/mx_r2/runtime/cl417-mx-s20261007-v2/runs/419f3d89d8a64662975b40c5c7da31c9
err() { echo "RESULT_ERROR $*"; exit 20; }
gpu() {
  echo "GPU_BEGIN|$1|$(date -Iseconds)"
  nvidia-smi --query-gpu=index,memory.used,memory.total,utilization.gpu --format=csv,noheader || err "nvidia-smi $1"
  nvidia-smi --query-compute-apps=gpu_uuid,pid,used_memory --format=csv,noheader || err "nvidia-smi apps $1"
  for p in $JOB $ENTRY; do echo "MX|$1|$p|$(stat -c %U /proc/$p 2>/dev/null)|$(sed 's/^.*) //' /proc/$p/stat 2>/dev/null | cut -d' ' -f20)"; done
  echo "MX_STEPS|$1|$(wc -l < $MXRUN/step_log_rank0.jsonl)"
  echo "GPU_END|$1"
}
WANT='98c38758bfe7d89b1011e315d9ae58feb5eb9b10c823a6e8048a72b4bac19219  src/entry_budget.py
c9ab6d4a26f023afb3ddd7f59bc6f078eb9613efb12c69ed9aea8e1036bfe400  src/entry_checkpoint.py
b76d053c8725f068c0e6c4022af6288f42412d81a385d31d651454abce8a5d6d  src/entry_config.py
62a54dc1960694a686407b3afe1a95d06b3d95ddeaae0b56e3bd4389ddb0ca5e  src/entry_determinism.py
9f2eff168408ab4be7d8c76fc34fa4ae418d4111f2946de1a64ff5c5f686c5e9  src/entry_env.py
efbefcc96cc3aa4ac6a0834f7d5eca55dd4a7da724d95f37bcd3b7636a403884  src/entry_launcher.py
5a3d366c0061167f4e9a29d427cdbc7a1b45238f720b5b658a28ea7a6f518a7c  src/entry_ledger.py
eff4a9e86df9388795025dac05560312797f2cf0de7dfcf99b7d625f79c61ba0  src/entry_lr_adapter.py
3b6f8a8be796f92ccdb57363304297701caf8f6413ec1d8394a13daf80a788cd  src/entry_samples.py
6dece0b72b716d36dfab7578ee7e75ed32adfe1fff16b031f84888f02fe303c9  src/entry_stop.py
69327cf2c473ca2aba8fdcc0f1451dc16e9e2c71a16e7a735abe55c7ab3bc3be  src/entry_verification.py
71fa2a11b4aea0ebe4d93bf04659a76e2380672a7b9d0ca53589172d3b390f66  src/lineage_check.py
a93c60108867f9b2309cca907f1f9205826f9a92f055a42a175f978b16f71592  src/train_entry.py
76178c94bd47d60ef4dd0a0ed381128a0b7295c3243a15ab56b9fcd0321fe930  bin/diag_init.py'
bytes() { ( cd "$OUT" && printf '%s\n' "$WANT" | sha256sum -c --quiet - ) || err "program bytes $1"; echo "BYTES|$1|ok|$(sha256sum < "$OUT/bin/diag_init.py" | cut -c1-64)"; }
run_one() {
  tag=$1
  want=$2
  input=$OUT/inputs/$tag.json
  [ "$(sha256sum < "$input" | cut -c1-64)" = "$want" ] || err "input $tag"
  echo "INPUT|$tag|$want"
  bytes "before_$tag"
  gpu "before_$tag"
  CHILD=(env -u PYTHONPATH -u ATEN_CPU_CAPABILITY -u MKL_CBWR CUBLAS_WORKSPACE_CONFIG=:4096:8 CUDA_DEVICE_ORDER=PCI_BUS_ID PYTHONHASHSEED=20261007 PYTHONPATH=/mnt/evo/thsxw/unitraj_av2_v1/repos/MetaDrive:/mnt/evo/thsxw/unitraj_av2_v1/repos/ScenarioNet CUDA_VISIBLE_DEVICES=)
  for k in ATEN_CPU_CAPABILITY MKL_CBWR; do
    if "${CHILD[@]}" env | grep -q "^$k="; then err "$k is set in the child"; else echo "CHILD_UNSET|$tag|$k"; fi
  done
  "${CHILD[@]}" env | grep -E '^(CUDA_VISIBLE_DEVICES|CUDA_DEVICE_ORDER|CUBLAS_WORKSPACE_CONFIG|PYTHONHASHSEED|PYTHONPATH|OMP_NUM_THREADS|MKL_NUM_THREADS|LC_ALL)=' | sed "s#^#CHILD_ENV|$tag|#"
  cd "$OUT" || err "cd"
  "${CHILD[@]}" nice -n 19 "$PY" -B "$OUT/bin/diag_init.py" "$OUT/src" "$input" "$want" "$OUT/runs/$tag" nocuda < /dev/null > "$OUT/logs/$tag.out" 2> "$OUT/logs/$tag.err"
  rc=$?
  echo "RUN_RC|$tag|$rc"
  sed -n "s#^DIAG #DIAG|$tag|#p" "$OUT/logs/$tag.out"
  tail -c 1500 "$OUT/logs/$tag.err" | sed "s#^#STDERR|$tag|#"
  bytes "after_$tag"
  gpu "after_$tag"
  [ "$rc" -eq 0 ] || err "diag_init $tag rc $rc"
  echo "STATE_FILE|$tag|$(sha256sum < "$OUT/runs/$tag/nocuda/initial_model_state.pt" | cut -c1-64)"
  echo "PARAM_FILE|$tag|$(sha256sum < "$OUT/runs/$tag/nocuda/param_sha.json" | cut -c1-64)"
}
echo "PART_START|B|$(hostname)|$(date -Iseconds)"
echo "MX_SEEDED|$(grep '"seeded"' $MXRUN/run_events.jsonl)"
run_one mx_v2 694797957eb9a5495acd2ae2e6bf8174e99fed7b1514ff774d25664a54b60d24
run_one my 7127b59b35c60d44af221d14d8f43ce7e69fcec339743a439a1c75fedeea6d81
echo "PART_END|B|$(date -Iseconds)"
