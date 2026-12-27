"""CL1148: script for 118 that puts the corrected dense_input.py into a new folder and walks arrays(...) over all 100 roots with it, no product written, CPU, 12 processes, nice 19. Usage: make_dry05.py <NN>"""
import hashlib, sys
from pathlib import Path
H = Path(__file__).resolve().parents[1]; nn = sys.argv[1]; new = {n: (H / 'code_06' / n).read_text(encoding='utf-8') for n in ('dense_input.py', 'ego_arrays.py')}
put = ''.join(f'test -e "$C/{n}" || cat > "$C/{n}" <<\'PYEOF\'\n{t}PYEOF\necho "{hashlib.sha256(t.encode()).hexdigest()}  $C/{n}" | sha256sum -c || exit 1\n' for n, t in new.items())
dry = (H / f'tools/dry_arrays_{nn}.py').read_text(encoding='utf-8')
f = H / f'scripts/dry118_{nn}.sh'
f.open('x', newline='\n', encoding='utf-8').write(f'''nvidia-smi --query-gpu=index,uuid,memory.used,utilization.gpu --format=csv,noheader
# CL1148 on 118: the corrected check over all 100 roots without writing a product. CPU only. Writes below /home/thsxw/cl1148_ctrain/diag and tmp_diag. Deletes nothing.
set -u
H=/home/thsxw/cl1148_ctrain; T=$H/tmp_diag; C=$H/diag/code_06; D=$H/diag/dry_{nn}; test -e "$D" && {{ echo "exists"; exit 1; }}; mkdir -p "$C" "$T" "$D"; cat /proc/loadavg
export CL1148_SET=full_v1 TMPDIR=$T XDG_CACHE_HOME=$T XDG_CONFIG_HOME=$T MPLCONFIGDIR=$T TORCH_HOME=$T PYTHONDONTWRITEBYTECODE=1 OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 CUDA_VISIBLE_DEVICES=
{put}cat > "$D/dry.py" <<'PYEOF'
{dry}PYEOF
date -Is; PY=/home/thsxw/cl820/cl823/venv/bin/python
for i in 0 1 2 3 4 5 6 7 8 9 10 11; do nice -n 19 "$PY" -B "$D/dry.py" $i 12 > "$D/part_$i.log" 2>&1 & done; wait
date -Is; grep -h "^CASE" "$D"/part_0.log; grep -h "^BAD\\|^STOP\\|Error" "$D"/*.log | head -20; grep -h "^PART" "$D"/*.log; echo "ROOTS_OK $(grep -h '^ROOT_OK' "$D"/*.log | wc -l)"
''')
print(hashlib.sha256(f.read_bytes()).hexdigest(), f.name)
