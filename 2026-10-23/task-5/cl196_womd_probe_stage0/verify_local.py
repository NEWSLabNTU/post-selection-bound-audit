"""Verify bound documents and every raw input without parsing trajectories."""
import hashlib
import json
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent
BINDINGS = {
    'cl196_womd_probe_stage0/PROMPT_CL196_womd_probe_stage0.md': '9eb365bfcdefcacae9ce2b954ad62bf1b922eca4627b4a2817ab7959675fb7cb',
    'cl194_external_view_womd_probe/WOMD_PROBE_RULES_v1_0.md': 'dd82985c4d6b8d0b0dd2333028eec9b09fd196e51b2c6f3ace4c0988ce005fb8',
    'cl194_external_view_womd_probe/PROBE_SHARDS_v1.txt': '3654dad48f63246c222a0f5397c0147191d1162998c7f574954484a6df1d839d',
    'cl193_womd_feasibility/REPORT_CL193.md': 'd4d2047623dfe9257104686952b55d466676baa2cec9902abe3eed3cf25b023b',
}

def digest(path):
    h = hashlib.sha256()
    with path.open('rb') as stream:
        for block in iter(lambda: stream.read(8 * 1024 * 1024), b''):
            h.update(block)
    return h.hexdigest()

results = []
for rel, expected in BINDINGS.items():
    actual = digest(ROOT / rel)
    results.append(dict(file=rel, expected=expected, actual=actual, match=actual == expected))
    assert actual == expected, rel
shards = [x for x in (ROOT / 'cl194_external_view_womd_probe/PROBE_SHARDS_v1.txt').read_text(encoding='utf-8-sig').splitlines() if x and not x.startswith('#')]
raw = Path('D:/Codex/womd_probe/raw/validation')
lines = (HERE / 'RAW_FILES_SHA256.txt').read_text(encoding='utf-8-sig').splitlines()
assert len(lines) == 21
assert [x.split(None, 1)[1].removeprefix('uncompressed_scenario_validation_') for x in lines[:-1]] == shards
for line in lines:
    expected, rel = line.split(None, 1)
    path = (raw / rel).resolve()
    actual = digest(path)
    results.append(dict(file=str(path), bytes=path.stat().st_size, expected=expected, actual=actual, match=actual == expected))
    (HERE / 'local_hash_verification.json').write_text(json.dumps(results, indent=2), encoding='utf-8')
    print(rel, actual == expected, path.stat().st_size, flush=True)
    assert actual == expected, rel
print('PASS: 4 bound documents and 21 raw files; shard names match.', flush=True)
