set -euCo pipefail
umask 077
D=/home/thsxw/cl1266_mtr139_highest
cd "$D"
trap 'rc=$?; echo "$(date -Is) $rc" > "$D/EXIT.txt"' EXIT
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
 sha256sum -c files.sha256
 sha256sum -c selected.sha256 --quiet
sha256sum -c - <<'PINS'
5bfaa1894bf1618c5c356836cfdb2b2b08df5c944f2d5a814fd02cfed7901e15  /home/thsxw/cl1254_mtr139/inputs.sha256
a44abd390e3965f453facd0911e899dd7fcecebb55a1b556569c94d809266034  /home/thsxw/cl1254_mtr139/env.sha256
8d2cc57c505518befb9def10bdf86eb79dd3443df21a8934109a5321dccad590  /home/thsxw/cl1254_mtr139/tools.sha256
PINS
for list in inputs env tools; do
 sha256sum -c /home/thsxw/cl1254_mtr139/$list.sha256 --quiet
 echo MATCH $list
done
 test "$(nvidia-smi -i 0 --query-gpu=uuid --format=csv,noheader)" = "$CUDA_VISIBLE_DEVICES"
 test "$(nvidia-smi -i 0 --query-gpu=memory.free --format=csv,noheader,nounits)" -ge 12288
 export PYTHONHASHSEED=202610$s
 if [ "$s" = 07 ]; then cd "$A"; else cd "$B"; fi
 left=$((3570-SECONDS+start))
 test "$left" -gt 0
 echo "GPU_START $s $(date -Is) $left"
 /usr/bin/timeout -k 3 "$left" "$A/runtime/bin/python" -Bu "$D/highest.py" "$s"
 echo "GPU_DONE $s $(date -Is)"
done
