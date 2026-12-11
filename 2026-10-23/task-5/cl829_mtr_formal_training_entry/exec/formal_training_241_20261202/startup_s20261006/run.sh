set -uo pipefail
root=/home/thsxw/mtr_formal_241
run="$root/formal_training_20261202/s20261006"
config="$root/formal_preparation_20261202/final/MTR_WOMD_S20261006_FINAL.json"
entry="$root/womd_accept_20261202_01/archive_entry_r2/entry_launcher.py"
/usr/bin/env -i PATH=/usr/local/cuda-12.8/bin:/usr/bin:/bin LD_LIBRARY_PATH=/usr/local/cuda-12.8/lib64 HOME="$run/home" TMPDIR="$run/tmp" TMP="$run/tmp" TEMP="$run/tmp" XDG_CACHE_HOME="$run/cache" XDG_CONFIG_HOME="$run/cache" XDG_DATA_HOME="$run/cache" MPLCONFIGDIR="$run/cache" TORCH_HOME="$run/cache" TORCH_EXTENSIONS_DIR="$run/cache" CUDA_CACHE_PATH="$run/cache" OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 WANDB_MODE=disabled /home/thsxw/cl870_mtr_5090_short/venv/bin/python -I -S -B "$entry" --mode train --config "$config" --config-sha256 b45939c5ea7d4fa35451febc0efd11b9506172f48b6f43faf201c50ff8e0c34f > "$run/stdout.txt" 2> "$run/stderr.txt"
rc=$?
/usr/bin/python3 -I -S -B - "$rc" "$run/exit.json" <<'CL829_EXIT'
import json,sys
from datetime import datetime,timezone
from pathlib import Path
with Path(sys.argv[2]).open('x',encoding='utf-8') as stream:
    json.dump({'exit_code':int(sys.argv[1]),'observed_utc':datetime.now(timezone.utc).isoformat()},stream,sort_keys=True)
CL829_EXIT
exit "$rc"
