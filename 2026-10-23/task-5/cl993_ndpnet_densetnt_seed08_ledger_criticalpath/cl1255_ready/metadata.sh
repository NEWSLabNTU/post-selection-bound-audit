set -eu
W=/mnt/p5plus/thsxw/ndpnet_densetnt_evalprep_20261203
N=/var/tmp/thsxw_dense08_root_20261211
L=$N/ledger_densetnt_20261008
date -Is
hostname
id -un
nvidia-smi --query-gpu=index,uuid,name,memory.free,utilization.gpu,driver_version --format=csv
df -B1 "$W" "$N"
for f in "$W"/{entry_s08,venv/bin/python,venv/pyvenv.cfg,runtime/dense06_np1264,native_v1/windows.jsonl,native_v1/summary.json,sources/densetnt/formal} "$N"/{runtime/full_densetnt_20261008,checkpoints/densetnt/20261008/last.pt,run_ledger_08_root.sh} "$L"/{predictions.sqlite,receipt.json};do stat -c '%F %s %y %N' "$f" || echo "ABSENT $f"; done
ls -1 "$W/entry_s08" "$W/sources/densetnt/formal" "$N/runtime/full_densetnt_20261008" "$N/checkpoints/densetnt/20261008" "$L"
ls -d "$W/runtime/dense06_np1264"/numpy-*.dist-info "$W/venv/lib/python3.10/site-packages"/{torch-,protobuf-}*.dist-info
for f in "$W"/entry_s08/{predict_ledger_133.py,run_ledger_133.sh,shared_actions.py,registered_pool.py} "$N/run_ledger_08_root.sh" "$W/venv/pyvenv.cfg" "$L/receipt.json" "$W"/sources/densetnt/formal/*.py;do if [ -f "$f" ] && [ ! -L "$f" ];then sha256sum "$f";fi;done
date -Is
