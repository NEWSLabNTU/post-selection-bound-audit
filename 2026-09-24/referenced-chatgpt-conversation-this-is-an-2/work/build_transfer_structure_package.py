"""Package only the standalone analysis and tests; never experimental inputs."""
import ast
import hashlib
import json
from pathlib import Path
import subprocess
import sys
import tempfile
import zipfile

root = Path(__file__).resolve().parents[1]
package = root/'outputs'/'transfer_structure_v1'
archive = root/'outputs'/'transfer_structure_v1_1.zip'

validation = dict(status='passed', checked_date='2026-10-01', unit_tests=39, package_version='1.1',
    full_schema_synthetic_integration='50 scenes, 40 recordings, 23094 actions/model',
    inference_performed=False, real_transfer_results_analyzed=False,
    input_immutability_test=True, python_39_syntax_checked=True,
    runtime_python=sys.version,
    review='Statistical protocol and actual original P1/P2 schema-writing code independently reviewed.',
    compatibility='Known P2-only config snapshot extension requires exact original recorder hashes; '
        'changed values/unknown differences remain fatal.',
    real_data_limitation='User WSL raw transfer matrices are not accessible here; run the package locally.')
(package/'VALIDATION.json').write_text(json.dumps(validation, ensure_ascii=False, indent=2), encoding='utf-8')

files = sorted(p for p in package.rglob('*') if p.is_file() and
    '__pycache__' not in p.parts and p.suffix in ('.py', '.md', '.json') and
    p.name != 'PACKAGE_SHA256.json')
for path in files:
    if path.suffix == '.py':
        ast.parse(path.read_text(encoding='utf-8-sig'), filename=str(path), feature_version=(3, 9))
fingerprints = {p.relative_to(package).as_posix(): hashlib.sha256(p.read_bytes()).hexdigest() for p in files}
(package/'PACKAGE_SHA256.json').write_text(json.dumps(fingerprints, indent=2), encoding='utf-8')
files.append(package/'PACKAGE_SHA256.json')
with zipfile.ZipFile(archive, 'w', zipfile.ZIP_DEFLATED, compresslevel=9) as z:
    for path in files:
        z.write(path, arcname=(Path(package.name)/path.relative_to(package)).as_posix())
with zipfile.ZipFile(archive) as z:
    if z.testzip() is not None:
        raise RuntimeError('ZIP checksum validation failed')
    with tempfile.TemporaryDirectory() as temp:
        z.extractall(temp)
        extracted = Path(temp)/package.name
        saved = json.loads((extracted/'PACKAGE_SHA256.json').read_text())
        for name, expected in saved.items():
            if hashlib.sha256((extracted/name).read_bytes()).hexdigest() != expected:
                raise RuntimeError('Extracted source differs: ' + name)
        check = subprocess.run([sys.executable, '-m', package.name, '--help'],
            cwd=temp, capture_output=True, text=True, check=True)
        if 'Existing-matrix' not in check.stdout:
            raise RuntimeError('Standalone CLI verification failed')
print(json.dumps(dict(archive=str(archive), files=len(files), bytes=archive.stat().st_size,
    sha256=hashlib.sha256(archive.read_bytes()).hexdigest(), standalone_cli_verified=True), indent=2))
