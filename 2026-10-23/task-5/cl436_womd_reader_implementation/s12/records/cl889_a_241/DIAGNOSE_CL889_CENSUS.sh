set -eu
py=/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python
"$py" -I -B - <<'PYEOF'
from collections import Counter
from pathlib import Path
import hashlib
import json
import re

task = Path('/mnt/evo/thsxw/cl436_a_dev35')
raw = (task / 'bindings/source_plan.json').read_bytes()
if hashlib.sha256(raw).hexdigest() != '4b5b6f6b7af64df70d64a603accdae9d57291fbef4f9ec5c4bade3d2b597bf31':
    raise SystemExit('source plan digest')
cfg = json.loads(raw)['inputs']


def get(p, pin):
    if p.resolve(strict=True) != p:
        raise SystemExit('source path alias')
    data = p.read_bytes()
    if hashlib.sha256(data).hexdigest() != pin:
        raise SystemExit('source metadata digest')
    return [json.loads(row) for row in data.splitlines()]


def keys(rows):
    return [(row['superset_index'], row['scenario_id']) for row in rows]


def bounded(value):
    return value if isinstance(value, str) and re.fullmatch(r'[A-Za-z_][A-Za-z0-9_]{0,64}', value) else '<other>'


original_cache = get(Path(cfg['cache']['dir']) / 'WINDOWS.jsonl', cfg['cache']['index_sha256'])
stage = get(Path(cfg['formal_root']) / cfg['stage0'][0], cfg['stage0'][1])
excluded = get(Path(cfg['formal_root']) / cfg['excluded'][0], cfg['excluded'][1])
cached = keys(original_cache)
stage_keys = keys(stage)
ex_keys = set(keys(excluded))
classes = Counter((bounded(r.get('exception_type')), bounded(r.get('function'))) for r in excluded)
print(json.dumps({'stage_rows': len(stage_keys), 'stage_distinct_index': len({i for i, _ in stage_keys}),
                  'stage_distinct_id': len({s for _, s in stage_keys}), 'cached_rows': len(cached),
                  'excluded_rows': len(excluded), 'excluded_distinct_keys': len(ex_keys),
                  'exception_classes': [{'exception_type': e, 'function': f, 'count': n}
                                        for (e, f), n in sorted(classes.items())],
                  'matches_required_exception_class': classes.get(('IndexError', 'find_true_segments'), 0),
                  'cache_exception_intersection': len(set(cached) & ex_keys),
                  'stage_minus_cache_exceptions': len(set(stage_keys) - (set(cached) | ex_keys)),
                  'cache_exceptions_minus_stage': len((set(cached) | ex_keys) - set(stage_keys))}, sort_keys=True))
PYEOF
