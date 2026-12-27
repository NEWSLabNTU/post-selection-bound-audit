set -euCo pipefail
umask 077
D=/home/thsxw/cl1254_mtr139
cd "$D"
trap 'rc=$?; echo "$(date -Is) $rc" > "$D/GPU_EXIT.txt"' EXIT
A=/var/tmp/thsxw_mtr_womd07_139_20261210
B=/var/tmp/thsxw_mtr_womd08_139_20261212
export PYTHONPATH="$A/shared/code/derived:$A/shared/repos/MetaDrive:$A/shared/repos/ScenarioNet"
export CUBLAS_WORKSPACE_CONFIG=:4096:8 CUDA_DEVICE_ORDER=PCI_BUS_ID PYTORCH_CUDA_ALLOC_CONF=expandable_segments:True
export CUDA_CACHE_PATH="$D/cuda_cache" TORCH_HOME="$D/torch_home" MPLCONFIGDIR="$D/mpl" XDG_CACHE_HOME="$D/cache"
export CUDA_VISIBLE_DEVICES=GPU-e60def5c-10c0-7af4-fe88-85515bcea7f6
start=$SECONDS
for s in 07 08; do
 cd "$D"
 date -Is
 sha256sum -c gpu_files.sha256 --quiet
 sha256sum -c env.sha256 > "verified_$s.log"
 sha256sum -c inputs.sha256 --quiet
 sha256sum -c tools.sha256 --quiet
 sha256sum -c pred.sha256
 sha256sum -c history.sha256
 test "$(nvidia-smi -i 0 --query-gpu=uuid --format=csv,noheader)" = "$CUDA_VISIBLE_DEVICES"
 test "$(nvidia-smi -i 0 --query-gpu=memory.free --format=csv,noheader,nounits)" -ge 12288
 export PYTHONHASHSEED=202610$s
 if [ "$s" = 07 ]; then cd "$A"; else cd "$B"; fi
 left=$((1790-SECONDS+start))
 test "$left" -gt 0
 echo "GPU_START $s $(date -Is) $left"
 /usr/bin/timeout -k 3 "$left" "$A/runtime/bin/python" -Bu "$D/replay.py" "$s"
 echo "GPU_DONE $s $(date -Is)"
done
