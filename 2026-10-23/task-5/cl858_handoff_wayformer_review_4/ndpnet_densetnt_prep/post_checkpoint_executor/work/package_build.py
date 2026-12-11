from pathlib import Path
import base64,json
w=Path(__file__).parent
prep=w.parents[1]
files={'build_native.py':w/'build_native.py','womd_roster.py':prep/'shared/womd_roster.py','scenario_descriptor_set.pb':prep/'densetnt/executor/records/scenario_descriptor_set.pb'}
lines=['nvidia-smi','set -eu','umask 077','mkdir -p /home/thsxw/ndpnet_densetnt_evalprep_20261203','export CUDA_VISIBLE_DEVICES= PYTHONDONTWRITEBYTECODE=1 OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1',"python3 -B - <<'PY'",'from pathlib import Path','import base64',"root=Path('/home/thsxw/ndpnet_densetnt_evalprep_20261203')"]
for name,path in files.items():
    lines+=['with (root/'+repr(name)+").open('xb') as f:f.write(base64.b64decode("+repr(base64.b64encode(path.read_bytes()).decode())+'))']
lines+=['PY','cd /home/thsxw/ndpnet_densetnt_evalprep_20261203','ionice -c3 nice -n 19 /mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python -B build_native.py']
(w/'build_native_241.sh').write_text('\n'.join(lines)+'\n')
(w/'ACCEPTANCE_PLAN.md').write_text('''# Acceptance plan — native input and shared physical actions
Tier 1; preparation only. Authoritative counts and semantics: r2 dispatch.
A: build_native.py (c3e5e31079d9ef1c46d962889b5d3035cfe1cdd609a97666986c01ea32670a6d) compares exact registered retained/excluded sets, physical SDC, raw20, full ordered history pool, 5858/3247/2611/96660 counts. True case: unchanged index/payload; false case: one changed physical ID must fail equality. A additionally requires independent 118 payload readback; a successful 241 build alone does not pass A.
B: actual common action table to native encoder to prediction writer for S0, compact deletion, compact replacement with appended outside actor, and move-to-end reorder. True case: emitted and consumed order agree; false case: swapping one consumed ID must fail. Six native modes/scores and world-frame metre trajectories are retained without score renormalization. Terminal checkpoint runs remain pending unless observed.
Builder reads native protobuf on 241 and immediately drops all track/signal/timestamp future rows plus prediction annotations. No future-based population selection. All native static map fields and full historical track pool remain. Start/end deserialization metadata is retained and will be appended to the public access log. Foreground CPU nice19/idle I/O; no GPU reservation, training modification, formal ledger run, or unattended process.
''')
