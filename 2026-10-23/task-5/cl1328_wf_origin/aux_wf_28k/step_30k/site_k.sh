#!/bin/bash
nvidia-smi --query-gpu=index --format=csv,noheader >/dev/null 2>&1 || { printf '%s\n' W06_K_HOLD; exit 75; }
set -euo pipefail
umask 077
ulimit -c 0
exec 2>/dev/null
trap 'printf "%s\n" W06_K_HOLD' EXIT
cd /home/thsxw/WF_W06_30H
[[ "$(hostname)" == newslab-server-241 && "$(id -u)" == 1000090 && "$(pwd -P)" == "$PWD" ]]
for d in . orders keeper once; do
  [[ -d "$d" && ! -L "$d" && "$(stat -c %u:%a "$d")" == 1000090:700 ]]
done
for f in batch_k.pyz orders/leader w06.pyz seed_h.sh; do
  [[ -f "$f" && ! -L "$f" && "$(stat -c %u:%a:%h "$f")" == 1000090:600:1 ]]
done
[[ ! -e once/W06-K.outer && ! -L once/W06-K.outer && ! -e once/W06-K && ! -L once/W06-K ]]
printf '%s  %s\n' 'adc7648601e8397ac477683d4d6d7d02db82b69bfdb84462b528982dec00001c' batch_k.pyz '181f1035a41fb4dcfe6b56fd0fc7bbe3bd80eb361b55a1d54ad44bcb36c508c8' '/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python' | sha256sum --status --strict -c -
runner='
set -euo pipefail
umask 077
ulimit -c 0
cd /home/thsxw/WF_W06_30H
exec </dev/null >/dev/null 2>&1
tmux set-option -p -t "$TMUX_PANE" remain-on-exit on
set -C
exec 3>once/W06-K.outer
printf "START %s\n" "$$" >&3
printf "%s  %s\n" "adc7648601e8397ac477683d4d6d7d02db82b69bfdb84462b528982dec00001c" batch_k.pyz "181f1035a41fb4dcfe6b56fd0fc7bbe3bd80eb361b55a1d54ad44bcb36c508c8" "/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python" | sha256sum --status --strict -c -
rc=0
env -u LD_PRELOAD -u LD_LIBRARY_PATH -u BASH_ENV -u ENV CUDA_VISIBLE_DEVICES="" OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 NUMEXPR_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1 /mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python -IB -X utf8 "$PWD/batch_k.pyz" 3>&- || rc=$?
printf "OUTER %s\n" "$rc" >&3
exec 3>&-
exit "$rc"'
tmux new-session -d -s WF-W06-K -c "$PWD" "exec /bin/bash --noprofile --norc -c '$runner'" </dev/null >/dev/null
trap - EXIT
printf '%s\n' W06_K_SUBMITTED
