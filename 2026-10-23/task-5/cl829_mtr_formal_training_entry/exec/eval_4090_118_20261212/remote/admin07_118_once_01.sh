nvidia-smi -i 1 --query-gpu=timestamp,index,uuid,name,memory.total,memory.used,memory.free,driver_version --format=csv,noheader || exit $?
set -eu
date -Is
hostname
id -un
H=/home/thsxw
E=$H/mtr_eval_118_20261212
P=$E/prod_r1
N=$H/labdrive_home/mtr_formal/nuplan
D=$N/dev_input_20261212
O=$N/eval_4090_checks_20261212
V=$H/cl820/cl823/venv
awk '/^(MemTotal|MemAvailable|SwapTotal|SwapFree):/ {print}' /proc/meminfo
df -B1 --output=fstype,size,used,avail,target "$H" "$H/labdrive_home"
meta() {
    if [ -e "$1" ] || [ -L "$1" ]; then
        stat -c 'META %n type=%F bytes=%s mtime=%y' -- "$1"
    elif [ -x "$(dirname "$1")" ]; then
        printf 'ABSENT %s\n' "$1"
    else
        printf 'PARENT_UNAVAILABLE %s\n' "$1"
    fi
}
for f in "$E" "$V/bin/python" "$E/payload/A1_EVAL_CONFIG.json" "$E/payload/WEIGHTS_07_E40.json" "$P/payload/EVAL_07_118_GPU1.json" "$E/tools/formal_model_118.py" "$P/tools/ledger_4090_s07_pc.py" "$P/tools/compare_ledgers.py" "$P/jobs/checks_gpu1_s07" "$P/log/checks_gpu1_s07" "$N/20261007/epoch=040-b15404687ffde446a.ckpt.replica" "$D/windows" "$D/WINDOWS.jsonl" "$D/RESULT.json" "$D/FILES_SHA256.txt" "$P/ctl" "$P/spool" "$O"; do meta "$f"; done
for tag in future128 formal_off cert_off formal_perm formal_batch64 future1 originals; do
    name=gpu1_${tag}_s07
    for base in "$P/ctl" "$P/spool" "$O"; do meta "$base/$name"; done
done
for f in "$E/tools/formal_model_118.py" "$P/tools/compare_ledgers.py" "$P/tools/ledger_4090_s07_pc.py"; do
    if [ -f "$f" ] && [ ! -L "$f" ]; then sha256sum -- "$f"; fi
done
if [ -x "$V/bin/python" ]; then "$V/bin/python" -IBS -V; fi
S=$V/lib/python3.10/site-packages
for pkg in torch numpy nvidia_cudnn_cu12 nvidia_cuda_runtime_cu12 pytorch_lightning lightning; do
    for f in "$S"/"$pkg"-*.dist-info/METADATA; do
        if [ -f "$f" ]; then awk '/^Name: |^Version: /{print} /^Version: /{exit}' "$f"; else echo "NO_LOCAL_METADATA $pkg"; fi
    done
done
date -Is
