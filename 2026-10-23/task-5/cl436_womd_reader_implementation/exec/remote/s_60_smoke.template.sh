nvidia-smi --query-gpu=index,memory.used,utilization.gpu --format=csv,noheader | head -2
R=/home/thsxw/cl436_womd_reader; D=$R/smoke___TAG__
PY=/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python
V12=/home/thsxw/cl131/policy_pipeline_v1_2_cl224/supp01/code
test -e $D && { echo "STOP: $D exists"; exit 3; }
mkdir -p $D $R/tmp
echo "__B64__" | base64 -d > $D/code.tar
got=$(sha256sum $D/code.tar | cut -c1-64); [ "$got" = "__TARSHA__" ] || { echo "STOP: tar"; exit 4; }
cd $D && tar -xf code.tar
export CUDA_VISIBLE_DEVICES= OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 TMPDIR=$R/tmp PYTHONDONTWRITEBYTECODE=1
export PYTHONPATH=$D:$D/cl298:$D/frozen:$V12
cat > $D/smoke.py <<'PYEOF'
import json, os, sys, traceback
import numpy as np
from standin.cohort import default_layout, make_cohort
from womdr import inputs as IN
from womdr import noise as NZ
from womdr import receipts as RCP
from womdr.common import Stop
root = sys.argv[1]
out = {}
for name, opts in [('ok', {}), ('common', {'wave2_common_extra_line': True}),
                   ('imap', {'wave2_imap_changes_earlier': True}), ('guard', {'guard_is_blocked': True})]:
    rec = out.setdefault(name, {})
    try:
        rng = np.random.Generator(np.random.PCG64(11))
        cfg = make_cohort(os.path.join(root, name), default_layout(rng, 160), options=opts)
        cfg = json.loads(json.dumps(cfg))
        cache = IN.Cache(cfg['cache'])
        metas = {w: cache.load(i, arrays=False)[0] for i, w in enumerate(cache.ids)}
        tot = RCP.roster_totals(cache.ids, metas)
        RCP.same_pin_all_seeds(cfg)
        for s in (20261006, 20261007, 20261008):
            g = RCP.bind_noise_gates(cfg['noise_gates'][str(s)], s, tot, cfg)
            seal = NZ.Seal(cfg['noise'], s, cfg, cache, metas, None)
            rec[s] = {'gates': sorted(k for k, v in g.items() if v['status'] != 'pass'), 'parts': len(seal.parts),
                      'data': os.path.relpath(seal.data, root)}
        rec['result'] = 'pass'
    except Stop as e:
        rec['result'] = ['stop', e.category, e.detail]
    except Exception:
        rec['result'] = ['error', traceback.format_exc()[-1500:]]
try:
    from standin import harness_supp as HS
    chk, ev = HS.real_receipts_check()
    out['real'] = {'failed': sorted(k for k, v in chk.items() if not v), 'n': len(chk),
                   'cl308': {str(k): v for k, v in ev['cl308'].items()}, 'waves': ev.get('cl308_waves')}
except Exception:
    out['real'] = ['error', traceback.format_exc()[-2500:]]
print(json.dumps(out, indent=1, sort_keys=True, default=str))
PYEOF
nice -n 19 ionice -c2 -n7 $PY -B $D/smoke.py $D/work 2>&1 | tail -c 9000
