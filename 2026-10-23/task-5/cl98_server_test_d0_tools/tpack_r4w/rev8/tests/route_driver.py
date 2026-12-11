"""Runs the AutoBot route once in a clean process, so each case starts with an empty sys.modules.  Test use only.
argv: spec.json.  Prints one JSON line.  A real ImportError is left to end the process with its traceback, as in the entry."""
import json
import sys
import types

with open(sys.argv[1], encoding='utf-8') as handle:
    SPEC = json.load(handle)
sys.path.insert(0, SPEC['src'])
sys.path.insert(1, SPEC['root'])
for path in SPEC.get('extra_sys_path', []):
    sys.path.append(path)
import train_entry  # noqa: E402

if SPEC.get('bypassed') is not None:
    train_entry.BYPASSED_INIT_SHA256 = SPEC['bypassed']
for name, attrs in SPEC.get('preload', {}).items():
    module = types.ModuleType(name)
    for key, value in attrs.items():
        setattr(module, key, value)
    sys.modules[name] = module
out = {}
values = {'unitraj_root': SPEC['root'], 'bound_source_sha256': SPEC['bound']}
try:
    record, build_dataset, build_model = train_entry.load_autobot_route(values)
    out.update(record=record, status='routed')
    config = types.SimpleNamespace(method=types.SimpleNamespace(model_name=SPEC.get('model_name', 'autobot')))
    for label, call in (('dataset', lambda: build_dataset(config, val=False)), ('model', lambda: build_model(config))):
        if SPEC.get('build'):
            try:
                built = call()
                out[label] = {'class': type(built).__name__, 'seen': getattr(built, 'seen', None)}
            except train_entry.Refused as exc:
                out[label] = {'refused': str(exc), 'code': exc.code}
except train_entry.Refused as exc:
    out.update(status='refused', refused=str(exc), code=exc.code)
out['unitraj_modules'] = sorted(n for n in sys.modules if n == 'unitraj' or n.startswith('unitraj.'))
out['natten_loaded'] = 'natten' in sys.modules
print(json.dumps(out, sort_keys=True))
