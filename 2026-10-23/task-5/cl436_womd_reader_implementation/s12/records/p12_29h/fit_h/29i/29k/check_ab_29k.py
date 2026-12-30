"""New 29K digest-derived source, original axis, S0 and bounded admin cases."""

import copy
import io
import json
import subprocess
import sys
import zipfile
from pathlib import Path
from tempfile import TemporaryDirectory
from types import SimpleNamespace

HERE = Path(__file__).resolve().parent
NEXT = HERE.parent / 'next'
for entry in (HERE, NEXT, HERE.parent, HERE.parent.parent, HERE.parent.parent.parent):
    sys.path.insert(0, str(entry))

import source_ab_29k as s
import worker_ab_29k as w
from autobot_c436_owner_r2 import BoundView
from autobot_p12 import InputError
from check_ab_live_ports_29i_r2 import AXIS, INDICES, synthetic
from check_rebuild_s0_29i import FROZEN, expected_csv


def check(name, observed, expected):
    print(f'{name}: observed={observed!r} expected={expected!r}', flush=True)
    if observed != expected:
        raise AssertionError(name)


def refuse(name, call, expected):
    try:
        call()
    except InputError as e:
        check(name, str(e), expected)
    else:
        raise AssertionError(name)


def make_case():
    cfg, files, _ = synthetic()
    meta = []
    for key, index in reversed(tuple(zip(AXIS, INDICES))):
        meta.append(dict(window_id=key, scenario_id=key, superset_index=index, status='cached',
                         meta_file='must-not-open.json', npz_file='must-not-open.npz',
                         meta_sha256='1' * 64, npz_sha256='2' * 64,
                         native=1, deletion=2, replacement=3, order=2))
    raw_cache = b''.join(json.dumps(row).encode() + b'\n' for row in meta)
    files[s.CACHE_MEMBER] = raw_cache
    cfg['cache']['index_sha256'] = s.digest(raw_cache)
    for seed in s.SEEDS:
        key = seed, 'HEADER.json'
        header = json.loads(files[key])
        header.update(cache_index_sha256=s.digest(raw_cache), tools_sha256=s.TOOLS_SHA)
        files[key] = json.dumps(header).encode()
        cfg['ledgers'][str(seed)]['header_sha256'] = s.digest(files[key])
    cfg['s0_features'][str(s.SEEDS[-1])][1] = s.digest(expected_csv())
    return cfg, files


def generate(cfg, files, writer, opens, trace):
    by_path = {info.path: key for key, info in s.member_map(cfg).items()
               if key != s.REBUILT_MEMBER}
    for seed in s.SEEDS:
        for k in files:
            if k[0] == seed and k[1].startswith('w/'):
                by_path[cfg['ledgers'][str(seed)]['dir'] + '/' + k[1]] = k

    def read(path):
        opens.append(path)
        return files[by_path[path]]

    return s.expanded_cell(cfg, writer, BoundView, lambda *r: trace.append(r), read)


def source_tests():
    cfg, files = make_case()
    writer = s.bind_s0_writer(FROZEN)
    opens, trace = [], []
    data, view, rep = generate(cfg, files, writer, opens, trace)
    check('double_key_anchor_roundtrip', tuple(tuple(json.loads(pin)) for pin in view.pins),
          tuple(zip(AXIS, INDICES)))
    check('full_and_replacement_supports', (data['axis'], len(view.columns), len(rep['columns'])), (AXIS, 20, 36))
    check('cache_roster_only_and_once_per_file',
          (sum('/cache/' in path for path in opens), len(opens), len(set(opens)),
           any(path.endswith(s.REBUILT_MEMBER[1]) for path in opens)), (1, 20, 20, False))
    check('administrative_trace_shape', (len(trace), {len(row) for row in trace}), (40, {3}))

    corrupt = dict(files)
    wrong_cfg = copy.deepcopy(cfg)
    key = s.SEEDS[1], 'INDEX.json'
    index = json.loads(corrupt[key])
    index[0]['superset_index'] += 1
    corrupt[key] = json.dumps(index).encode()
    wrong_cfg['ledgers'][str(key[0])]['index_sha256'] = s.digest(corrupt[key])
    opens = []
    refuse('one_signed_index_axis_mismatch', lambda: generate(wrong_cfg, corrupt, writer, opens, []),
           'original-ledger-axis')
    check('axis_mismatch_before_any_shard', any('/w/' in path for path in opens), False)

    corrupt = dict(files)
    wrong_cfg = copy.deepcopy(cfg)
    key = s.SEEDS[-1], 'HEADER.json'
    header = json.loads(corrupt[key])
    header['tools_sha256'] = '0' * 64
    corrupt[key] = json.dumps(header).encode()
    wrong_cfg['ledgers'][str(key[0])]['header_sha256'] = s.digest(corrupt[key])
    opens = []
    refuse('one_independent_tools_mismatch', lambda: generate(wrong_cfg, corrupt, writer, opens, []),
           'issued-header')
    check('tool_mismatch_before_any_shard', any('/w/' in path for path in opens), False)

    corrupt = dict(files)
    wrong_cfg = copy.deepcopy(cfg)
    seed = s.SEEDS[0]
    index = json.loads(files[seed, 'INDEX.json'])
    shard = seed, index[0]['file']
    raw = io.BytesIO(files[shard])
    with zipfile.ZipFile(raw, 'a') as archive:
        archive.writestr('fabricated-extra.npy', b'fixture')
    corrupt[shard] = raw.getvalue()
    index[0]['sha256'] = s.digest(corrupt[shard])
    corrupt[seed, 'INDEX.json'] = json.dumps(index).encode()
    wrong_cfg['ledgers'][str(seed)]['index_sha256'] = s.digest(corrupt[seed, 'INDEX.json'])
    refuse('extra_archive_member_even_with_matching_digest', lambda: generate(wrong_cfg, corrupt, writer, [], []),
           'shard-columns')


AUDIT = r"""
from pathlib import Path
from tempfile import TemporaryDirectory
from types import SimpleNamespace
import json,sys
here=Path(sys.argv[1])
root=Path(sys.argv[2])
sys.path[:0]=[str(here),str(here.parent/'29j'),str(here.parent/'next')]
import worker_ab_29k as w
import worker_ab_29j as base
import autobot_c436_owner_r2 as om
w.SITE=root
w.fixed=lambda *args:b'fabricated'
class Source:
    @staticmethod
    def bind(config, manifest, frozen, view, trace):
        def read():
            trace(20261006,'shard','attempt')
            trace(20261006,'shard','opened')
            return object(),object(),object()
        return read
w.import_bound=lambda *args: Source
def run(reader):
    assert len(reader()) == 3
    raise ValueError('raw fixture text that must not leave custody')
try:
    w.custody(base,om,{'source_sha256':'f'*64})(run)
except ValueError as e:
    assert str(e).startswith('raw fixture')
else:
    raise AssertionError('failure unexpectedly accepted')
doc=json.loads((root/'admin_AB29K01'/'CL436_INPUT_ADMIN.json').read_bytes())
assert doc['stage']=='common-cpu' and doc['code']=='engine-or-input-error'
assert doc['open_roles']==[dict(seed=20261006,role='shard',status='attempt',count=1),
                           dict(seed=20261006,role='shard',status='opened',count=1)]
assert sorted(x.name for x in (root/'attempts'/'AB29K01').iterdir())==['OWNER_RETURN.json','START.json']
print('only two attempt marks and bounded admin copy after a fabricated failure')
"""


def control_tests():
    release = dict(purpose=w.PURPOSE, cell='AutoBot', site='241', attempt=w.ATTEMPT,
                   worker_sha256='a' * 64, source_sha256='b' * 64, launcher_sha256='c' * 64,
                   stage_manifest_sha256=w.STAGE_SHA, config_sha256=w.CONFIG_SHA,
                   code_manifest_sha256=w.MANIFEST_SHA)
    raw = json.dumps(release).encode()
    check('approval_can_be_computed_before_input', w.release_record(raw, w.sha(raw)) == release, True)
    raw = json.dumps(dict(release, attempt='wrong')).encode()
    try:
        w.release_record(raw, w.sha(raw))
    except ValueError as e:
        check('one_attempt_only', str(e), 'release-scope')
    else:
        raise AssertionError('wrong attempt')
    with TemporaryDirectory() as directory:
        root = Path(directory).resolve()
        (root / 'attempts').mkdir()
        (root / 'admin_AB29K01').mkdir()
        child = subprocess.run((sys.executable, '-IB', '-c', AUDIT, str(HERE), str(root)),
                               capture_output=True, text=True, check=False)
        check('bounded_failure_and_fixed_outputs', (child.returncode, child.stdout.strip(), child.stderr),
              (0, 'only two attempt marks and bounded admin copy after a fabricated failure', ''))


if __name__ == '__main__':
    source_tests()
    control_tests()
