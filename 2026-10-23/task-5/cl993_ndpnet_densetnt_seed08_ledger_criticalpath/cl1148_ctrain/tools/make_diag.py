"""Wrap one diagnosis program into a script for 118: written to the task folder there, run on the CPU with the job's environment. Usage: make_diag.py <py> <sh, new> [args]"""
import sys
from pathlib import Path
p, o = Path(sys.argv[1]), Path(sys.argv[2]); n = p.name
o.open('x', newline='\n').write(f'''nvidia-smi --query-gpu=index,uuid,memory.used,utilization.gpu --format=csv,noheader
# CL1148 diagnosis on 118, CPU only. Writes one program and temporary files below the task folder; nothing else.
set -u
H=/home/thsxw/cl1148_ctrain; T=$H/tmp_diag; mkdir -p "$H/diag" "$T"; export CL1148_SET=full_v1 TMPDIR=$T XDG_CACHE_HOME=$T XDG_CONFIG_HOME=$T MPLCONFIGDIR=$T TORCH_HOME=$T PYTHONDONTWRITEBYTECODE=1 OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 CUDA_VISIBLE_DEVICES=
test -e "$H/diag/{n}" && {{ echo "exists"; exit 1; }}
cat > "$H/diag/{n}" <<'PYEOF'
{p.read_text(encoding="utf-8")}PYEOF
date -Is; nice -n 10 /home/thsxw/cl820/cl823/venv/bin/python -B "$H/diag/{n}" {' '.join(sys.argv[3:])}; echo "RC $? $(date -Is)"
''')
