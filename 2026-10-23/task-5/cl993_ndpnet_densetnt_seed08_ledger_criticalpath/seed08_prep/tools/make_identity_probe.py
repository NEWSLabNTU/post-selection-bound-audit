"""Build a read-only 118 probe that runs the waiter's own sha() and input_identity() (source taken from the waiter by
AST, not retyped) on the real inputs, to report the duration and bytes read of the identity check (plan row P8).

Usage: python -B make_identity_probe.py <waiter> <config> <out probe script (new)>
The probe binds the config digests except the runner (not on 118 before the deploy), so it reports bytes hashed
without the runner and lists the runner as not hashed. It writes nothing, starts nothing that lasts, signals nothing.
"""
import ast
import json
import sys
from pathlib import Path

waiter, config, out = Path(sys.argv[1]), Path(sys.argv[2]), Path(sys.argv[3])
src = waiter.read_text(encoding='utf-8')
tree = ast.parse(src)
funcs = {n.name: ast.get_source_segment(src, n) for n in tree.body if isinstance(n, ast.FunctionDef)}
cfg = json.loads(config.read_text(encoding='utf-8'))
digests = {p: d for p, d in cfg['sha256'].items() if not p.endswith('/seed08_launcher/run_seed08.sh')}
body = '\n'.join([
    'nvidia-smi --query-gpu=index,uuid,memory.used,utilization.gpu --format=csv,noheader',
    'echo "PROBE_TIME $(date --iso-8601=seconds)"',
    "python3 -I -B - <<'PY'",
    'import datetime, hashlib, json, time',
    'from pathlib import Path',
    "R = Path('/home/thsxw/ndpnet_womd_prep_20261202')",
    "S = Path('/mnt/renegade/thsxw/ndpnet_womd_prep_20261202/store')",
    'cfg = ' + repr(dict(sha256=digests)),
    funcs['sha'],
    funcs['input_identity'],
    'problems, info = input_identity()',
    "print('IDENTITY_PROBE', json.dumps(dict(problems=problems, **info)))",
    "print('NOT_HASHED_BY_PROBE /home/thsxw/ndpnet_womd_prep_20261202/seed08_launcher/run_seed08.sh (deployed later)')",
    'PY',
    ''])
with open(out, 'x', encoding='utf-8', newline='\n') as f:
    f.write(body)
print('probe', out, 'functions', sorted(funcs))
