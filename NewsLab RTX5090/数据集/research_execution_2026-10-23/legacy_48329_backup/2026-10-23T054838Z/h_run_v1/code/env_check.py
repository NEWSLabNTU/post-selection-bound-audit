"""h_run_v1 step 0: environment and determinism-setting check. CPU side only; no model, no forward.
Compares the running environment with the label-generation run records
(data_size_learning_curve_v1/{SF,WF}_runtime.json) and with the settings in data.py."""
import os, sys, json, re
from pathlib import Path

BASE = Path('/root/autodl-tmp'); OUT = BASE / 'h_run_v1'; SRC = BASE / 'data_size_learning_curve_v1'


def main():
    assert sys.dont_write_bytecode is True, 'PYTHONDONTWRITEBYTECODE not in effect'
    assert os.environ.get('PYTHONDONTWRITEBYTECODE') == '1'
    assert os.environ.get('CUBLAS_WORKSPACE_CONFIG') == ':4096:8'
    import torch, numpy
    res = dict(python=sys.version, executable=sys.executable, real_executable=os.path.realpath(sys.executable),
               dont_write_bytecode=sys.dont_write_bytecode, torch=torch.__version__, torch_cuda=torch.version.cuda,
               numpy=numpy.__version__, cuda_available=torch.cuda.is_available(),
               GPU=torch.cuda.get_device_name(0) if torch.cuda.is_available() else None,
               CUBLAS_WORKSPACE_CONFIG=os.environ.get('CUBLAS_WORKSPACE_CONFIG'))
    # settings exactly as data.py line 37 applies them
    torch.use_deterministic_algorithms(True)
    torch.backends.cuda.matmul.allow_tf32 = False
    torch.backends.cudnn.allow_tf32 = False
    res.update(deterministic_algorithms=torch.are_deterministic_algorithms_enabled(),
               matmul_allow_tf32=torch.backends.cuda.matmul.allow_tf32,
               cudnn_allow_tf32=torch.backends.cudnn.allow_tf32,
               cudnn_benchmark=torch.backends.cudnn.benchmark)
    recs = {n: json.loads((SRC / f'{n}_runtime.json').read_text()) for n in ('SF', 'WF')}
    res['label_generation_runtime'] = recs
    checks = {}
    for n, r in recs.items():
        checks[n] = dict(torch_equal=r['torch'] == torch.__version__, GPU_equal=r['GPU'] == res['GPU'],
                         TF32_equal=(r['TF32'] is False) and res['matmul_allow_tf32'] is False and res['cudnn_allow_tf32'] is False,
                         CUDA_equal=r['CUDA'] is True and res['cuda_available'] is True)
    res['checks_vs_label_generation'] = checks
    # the determinism lines as they stand in data.py (text evidence, with line numbers)
    lines = (SRC / 'data.py').read_text(encoding='utf-8').splitlines()
    ev = {}
    for i, l in enumerate(lines, 1):
        if 'CUBLAS_WORKSPACE_CONFIG' in l or 'use_deterministic_algorithms' in l:
            ev[f'data.py:{i}'] = l.strip()[:220]
    res['data_py_settings'] = ev
    assert any("os.environ['CUBLAS_WORKSPACE_CONFIG']=':4096:8'" in v for v in ev.values())
    assert any('torch.use_deterministic_algorithms(True)' in v and 'matmul.allow_tf32=False' in v and 'cudnn.allow_tf32=False' in v for v in ev.values())
    res['passed'] = all(all(c.values()) for c in checks.values()) and res['deterministic_algorithms'] is True \
        and res['torch'] == '2.7.1+cu118' and 'RTX 4090' in (res['GPU'] or '')
    (OUT / 'env').mkdir(exist_ok=True)
    (OUT / 'env' / 'env_check.json').write_text(json.dumps(res, ensure_ascii=False, indent=1), encoding='utf-8')
    print(json.dumps(res, ensure_ascii=False, indent=1))
    if not res['passed']:
        raise SystemExit('ENVIRONMENT MISMATCH - stop and report')


if __name__ == '__main__':
    main()
