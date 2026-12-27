nvidia-smi --query-gpu=index,uuid,memory.used --format=csv,noheader
date -Is
P=/home/thsxw/mtr_formal_118/smoke_v1
/home/thsxw/cl820/cl823/venv/bin/python -I -B - "$P/reference_smoke_b.json" "$P/reference_smoke_c_r2.json" <<'PY'
import json, sys, hashlib
for f in sys.argv[1:]:
    raw = open(f, 'rb').read()
    d = json.loads(raw)
    print('FILE', f, hashlib.sha256(raw).hexdigest(), 'top keys', sorted(d.keys()))
    fields = d.get('fields', {})
    val = lambda k: fields.get(k, {}).get('value') if isinstance(fields.get(k), dict) else fields.get(k)
    for k in ('required_process_env', 'gpu_bus_id', 'accelerator', 'precision', 'float32_matmul_precision', 'deterministic', 'benchmark',
              'seed', 'python_executable', 'source_root', 'unitraj_root', 'route', 'output_dir', 'run_identity'):
        print('  ', k, json.dumps(val(k))[:400])
    code = val('entry_code_sha256') or {}
    print('   entry files', len(code), 'train_entry', code.get('train_entry.py'))
    print('   field names', sorted(fields.keys()))
    print('   mtr', json.dumps(d.get('mtr'))[:900])
PY
echo "== venv versions (GPUs hidden)"
/home/thsxw/cl820/cl823/venv/bin/python -I -B - <<'PY'
import sys, torch
print('python', sys.version.split()[0], 'torch', torch.__version__, 'cuda', torch.version.cuda, 'cudnn', torch.backends.cudnn.version())
PY
echo "== entry file digests"
(cd $P/entry && sha256sum *.py)
echo "== MTR model source digests"
(cd /home/thsxw/cl820/cl823/src && sha256sum unitraj/models/mtr/*.py)
echo PROBE_118_02_DONE
