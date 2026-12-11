from pathlib import Path

root = Path(__file__).resolve().parents[1]
package = root / 'outputs' / 'swap_followup_v1'
legacy = package / '_legacy'
legacy.mkdir(parents=True, exist_ok=True)
(legacy / '__init__.py').write_text('"""Audited persistence/statistics checks, without model imports."""\n', encoding='utf-8')
copies = {
    'common.py': root / 'outputs/transfer_structure_v1/common.py',
    'inputs_old.py': root / 'outputs/transfer_structure_v1/inputs.py',
    'statistics.py': root / 'outputs/confirmation_experiment_v1/confirmation_experiment_v1/statistics.py',
    'result_checks.py': root / 'outputs/confirmation_experiment_v1/confirmation_experiment_v1/result_checks.py',
}
for name, source in copies.items():
    content = source.read_text(encoding='utf-8')
    if name == 'result_checks.py':
        content = content.replace('from ._engine.common import', 'from .common import')
    (legacy / name).write_text(content, encoding='utf-8')
print('Copied read-only checks:', package)
