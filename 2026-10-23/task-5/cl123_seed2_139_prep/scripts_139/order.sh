#!/usr/bin/env bash
# CL123 sandbox on 139: data-order diagnostics (no training)
set -u
export LC_ALL=C
SBX=/mnt/wd/thsxw/cl123_sbx
D=$SBX/code_rev11
T=$SBX/tools
PY=/mnt/wd/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python
echo "=== gpu (checked first)"; nvidia-smi 2>&1 | head -30
nvidia-smi --query-gpu=index,pci.bus_id,uuid,memory.used --format=csv 2>&1; nvidia-smi --query-compute-apps=gpu_uuid,pid,process_name,used_memory --format=csv 2>&1
echo "=== host"; hostname; date -Is
echo "=== df"; df -B1 /mnt/wd
AVAIL=$(df -B1 --output=avail /mnt/wd | tail -1 | tr -d ' ')
echo "avail=$AVAIL"
if [ ! -d "$SBX" ]; then echo "STOP: $SBX missing"; echo "=== end"; exit 3; fi
if [ "$AVAIL" -lt 150000000000 ]; then echo "STOP: /mnt/wd available below 150,000,000,000 B, no new content"; echo "=== end"; exit 3; fi
OUT=$SBX/diag/order_01
if [ -e "$OUT" ]; then echo "STOP: $OUT exists"; echo "=== end"; exit 3; fi
mkdir -p "$OUT"; cd "$SBX" || exit 3
echo "=== order diagnostic s1_check (payload s1; no CUDA, no training)"
env -u PYTHONPATH -u ATEN_CPU_CAPABILITY -u MKL_CBWR PYTHONHASHSEED=20261006 CUBLAS_WORKSPACE_CONFIG=:4096:8 CUDA_DEVICE_ORDER=PCI_BUS_ID PYTHONPATH=/mnt/wd/thsxw/unitraj_av2_v1/repos/MetaDrive:/mnt/wd/thsxw/unitraj_av2_v1/repos/ScenarioNet CUDA_VISIBLE_DEVICES= "$PY" -B "$T/order_diag.py" "$D" "$SBX/payload/p_s1_139.json" c0429c7cc849036bb51a0d55a856fdd08e925d7c4c192d64353067b799972fe4 "$OUT" s1_check 123 < /dev/null > "$OUT/s1_check.out" 2>&1; echo "rc=$?"
grep -E "^ORDER" "$OUT/s1_check.out"; grep -E "Error|error|Traceback" "$OUT/s1_check.out" | tail -5
echo "=== order diagnostic s4_order (payload s4; no CUDA, no training)"
env -u PYTHONPATH -u ATEN_CPU_CAPABILITY -u MKL_CBWR PYTHONHASHSEED=20261007 CUBLAS_WORKSPACE_CONFIG=:4096:8 CUDA_DEVICE_ORDER=PCI_BUS_ID PYTHONPATH=/mnt/wd/thsxw/unitraj_av2_v1/repos/MetaDrive:/mnt/wd/thsxw/unitraj_av2_v1/repos/ScenarioNet CUDA_VISIBLE_DEVICES= "$PY" -B "$T/order_diag.py" "$D" "$SBX/payload/p_s4_139.json" 12e7bf7dfe975f552b40b19081b942bffdf8ca22f52eab98456858f1d94e0e6e "$OUT" s4_order 123 < /dev/null > "$OUT/s4_order.out" 2>&1; echo "rc=$?"
grep -E "^ORDER" "$OUT/s4_order.out"; grep -E "Error|error|Traceback" "$OUT/s4_order.out" | tail -5
echo "=== order diagnostic s5_order (payload s5; no CUDA, no training)"
env -u PYTHONPATH -u ATEN_CPU_CAPABILITY -u MKL_CBWR PYTHONHASHSEED=20261007 CUBLAS_WORKSPACE_CONFIG=:4096:8 CUDA_DEVICE_ORDER=PCI_BUS_ID PYTHONPATH=/mnt/wd/thsxw/unitraj_av2_v1/repos/MetaDrive:/mnt/wd/thsxw/unitraj_av2_v1/repos/ScenarioNet CUDA_VISIBLE_DEVICES= "$PY" -B "$T/order_diag.py" "$D" "$SBX/payload/p_s5_139.json" 98affb163cac4ba65dde894d6bf00b748b8a1cd8563d713262dcaf8d182a30a4 "$OUT" s5_order 123 < /dev/null > "$OUT/s5_order.out" 2>&1; echo "rc=$?"
grep -E "^ORDER" "$OUT/s5_order.out"; grep -E "Error|error|Traceback" "$OUT/s5_order.out" | tail -5
for f in "$OUT"/*/*; do sha256sum "$f"; done
for f in "$OUT"/*/sample_manifest.jsonl; do echo "$f lines=$(wc -l < "$f") head15744=$(head -n 15744 "$f" | sha256sum | cut -c1-64)"; done
du -sb "$OUT"
echo "=== end"
