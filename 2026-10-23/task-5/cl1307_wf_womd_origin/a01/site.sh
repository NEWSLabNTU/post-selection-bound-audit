set -eu
date -Is
id -un; hostname
w=/tmp3/thsxw_wf/womd_v1
p=/home/thsxw/cl464/venv310/bin/python
stat -c '%U %G %a %F %n' "$w" "$w"/{cache_lzf,converted,train,receipts/root_record} "$p"
df -B1 "$w"; df -i "$w"
readlink -f "$p"; sha256sum "$p"
"$p" -I -B -c 'import sys;print(sys.executable,sys.version,sys.path)'
nvidia-smi -L | head -2
nvidia-smi -i 0 --query-gpu=uuid,memory.free,memory.used --format=csv,noheader
nvidia-smi -i 0 --query-compute-apps=pid --format=csv,noheader,nounits
tmux -V
for n in wft_cl1307_entry wft_cl1306_a01 WF-T-CL1307-a01.intent WF-T-CL1307-a01.administrative.json; do if [[ -e "$w/$n" || -L "$w/$n" ]]; then echo "EXISTS $n"; exit 3; fi; done
if tmux has-session -t '=WF-T-CL1307-a01' 2>/dev/null; then echo SESSION_EXISTS; exit 4; fi
test -w "$w"
echo ABSENT_AND_PARENT_WRITABLE
