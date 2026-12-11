import ast
import hashlib
import json
from pathlib import Path
import zipfile

root = Path(__file__).parent / 'controlled_seed_extension_v1'
for path in root.rglob('*.py'):
    ast.parse(path.read_text(encoding='utf-8'), filename=str(path), feature_version=(3, 9))
old = root.parent / 'controlled_seed_diagnostics_v1'
unchanged = ['statistics.py', 'result_checks.py'] + [str(p.relative_to(root)).replace('\\', '/') for p in (root / '_engine').glob('*.py')]
for name in unchanged:
    assert (root / name).read_bytes() == (old / name).read_bytes(), name
validation = dict(
    cpu_unit_and_synthetic_integration_tests=23,
    tests_passed=True,
    python_3_9_syntax_verified=True,
    original_training_algorithm_ast_equality_verified=True,
    unchanged_inference_and_statistics_files=unchanged,
    gpu_smoke_and_actual_training='Pending execution on the user server; not run locally.',
    synthetic_test_data_are_not_experimental_results=True,
)
(root / 'VALIDATION.json').write_text(json.dumps(validation, ensure_ascii=False, indent=2), encoding='utf-8')
target = root.with_suffix('.zip')
with zipfile.ZipFile(target, 'w', compression=zipfile.ZIP_DEFLATED) as archive:
    for path in sorted(root.rglob('*')):
        if path.is_file() and '__pycache__' not in path.parts:
            archive.write(path, path.relative_to(root.parent).as_posix())
with zipfile.ZipFile(target) as archive:
    assert archive.testzip() is None
print('ZIP:', target)
print('Bytes:', target.stat().st_size)
print('SHA256:', hashlib.sha256(target.read_bytes()).hexdigest())
