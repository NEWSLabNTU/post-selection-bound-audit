nvidia-smi --query-gpu=index,memory.free --format=csv,noheader
# CL308 w1r2: read-only.  Are the blocked packages installed in the unitraj_cu128 env?  find_spec only (no import),
# outside the sandbox, nothing written.  Plus the torch version and the trace_rules lines that probe optional modules.
P=/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python
date -Ins
$P -I -B -c "
import importlib.util as u, sys
for n in ('tensorflow', 'h5py', 'waymo_open_dataset'):
    s = u.find_spec(n); print(n, None if s is None else s.origin)
print('blocked in sys.modules:', [n for n in ('tensorflow','h5py','waymo_open_dataset') if n in sys.modules])
"
$P -I -B -c "import importlib.metadata as m; print('torch', m.version('torch'))"
F=/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/lib/python3.10/site-packages/torch/_dynamo/trace_rules.py
sed -n 3680,3700p $F
grep -n '"tensorflow"\|"h5py"' $F | head -5
echo === end
