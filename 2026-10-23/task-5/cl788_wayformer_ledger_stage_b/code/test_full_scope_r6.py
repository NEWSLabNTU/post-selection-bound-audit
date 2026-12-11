"""Verify the expanded scope without constructing any Wayformer model."""
from pathlib import Path

from r6_scope import control_windows, require_gpu_scope
from wfledger.storage import file_sha, json_new


def bind(path, body):
    json_new(path, body)
    return dict(path=str(path), sha256=file_sha(path))


def rejects(name, callback, expected):
    try:
        callback()
    except ValueError as exc:
        assert expected in str(exc), str(exc)
        print(f'{name} observed={exc} expected contains {expected!r}')
        return
    raise AssertionError(f'{name} should be refused')


folder = Path(__file__).resolve().parents[1] / 'records/s05_r6_scope_fixture_01'
folder.mkdir()
cache = 'a'*64
manifest = 'b'*64
rows = [dict(key=dict(recording_id='dev', anchor_us=i, center_id='ego'), window_id=str(i)) for i in range(2915)]
index = dict(windows=rows, bindings=dict(window_manifest_sha256=manifest))
speed = bind(folder/'SPEED_WINDOWS.json', [dict(id='dev|3|ego'), dict(id='dev|1|ego')])
input_data = dict(scope='full', checks='pass', cache_sha256=cache, bindings=index['bindings'],
                  coverage=dict(all=dict(n=2915)), speed_sha256=speed['sha256'])
proof = bind(folder/'full.json', input_data)
subset = bind(folder/'four.json', [r['key'] for r in rows[:4]])
bindings = dict(dev=dict(windows=dict(sha256=manifest), rehearsal_sha256=subset['sha256']))
request = dict(step='formal', controls=dict(input_preflight=proof))
for seed in [20261006, 20261007, 20261008]:
    require_gpu_scope(dict(request, seed=seed, third_checkpoint={'path':'fixed-final.json'}), bindings, cache, index)
    print(f'full seed {seed} observed=allow expected=allow')
rejects('fourth seed', lambda: require_gpu_scope(dict(request, seed=20261009), bindings, cache, index), 'three registered seeds')
rejects('third checkpoint missing', lambda: require_gpu_scope(dict(request, seed=20261008), bindings, cache, index), 'final-checkpoint record')
rejects('one missing window', lambda: require_gpu_scope(dict(request, seed=20261006), bindings, cache,
                                                           dict(index, windows=rows[:-1])), 'accepted frozen full cache')
selected = [item['window_id'] for item in control_windows(request['controls'], rows)]
assert selected == ['3','1'], selected
print(f'full control windows observed={selected} expected={["3", "1"]}')
rehearsal = bind(folder/'rehearsal.json', dict(input_data, scope='rehearsal'))
trial = dict(request, controls=dict(input_preflight=rehearsal), subset=subset['path'], seed=20261007)
require_gpu_scope(trial, bindings, cache, dict(index, windows=rows[:4]))
print('four-window rehearsal observed=allow expected=allow')
rejects('reordered rehearsal windows', lambda: require_gpu_scope(trial, bindings, cache, dict(index, windows=rows[3::-1])),
        'four signed windows in order')
