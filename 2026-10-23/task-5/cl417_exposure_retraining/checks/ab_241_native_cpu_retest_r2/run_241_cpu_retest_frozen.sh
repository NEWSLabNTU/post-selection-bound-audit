#!/bin/sh
set -eu
umask 077
nvidia-smi --query-gpu=index,pci.bus_id,uuid --format=csv,noheader -i 1
H=/home/thsxw/cl417_exposure
R="$H/ab_cpu_retest_241_r2"
P=/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python
test "$(hostname -s)" = newslab-server-241
test "$(id -un)" = thsxw
test "$(id -u)" = 1000090
test -d "$H"
test -O "$H"
test "$(realpath -e "$H")" = "$H"
test -x "$P"
if [ -e "$R" ] || [ -L "$R" ]; then
  printf 'CPU_DIR_CONFLICT %s\n' "$R" >&2
  exit 4
fi
mkdir -m 700 -- "$R"
test -O "$R"
test "$(realpath -e "$R")" = "$R"
mkdir -m 700 -- "$R/home" "$R/tmp" "$R/cache" "$R/config"
cat > "$R/entry_route.py" <<'CPU_EOF'
BASE_DATASET_SHA256 = 'c190bd89a2dfbe9f278f4bfbd3b906810d5f37ff4bb8c66ba7ff2fa9de9701d3'


AUTOBOT_MODEL_NAME = 'autobot'


ROUTE_PACKAGES = ('datasets', 'models')


BYPASSED_INIT_SHA256 = {'unitraj/datasets/__init__.py': '0e80f3215659857ea89608bbacfd5a1917e890d8a0bd28997efea3eaac065485',
                        'unitraj/models/__init__.py': 'b9f44e55ab7cf669c2e82d8c6d28092249593f34503b45c56cb9b4eeacb7e120'}  # CL92 and T0 read these; deliberately not executed


AUTOBOT_CHAIN_FILES = ('unitraj/datasets/autobot_dataset.py', 'unitraj/datasets/base_dataset.py', 'unitraj/datasets/common_utils.py', 'unitraj/datasets/types.py',
                       'unitraj/models/autobot/autobot.py', 'unitraj/models/base_model/base_model.py', 'unitraj/utils/visualization.py')


EXIT_CONFIG, EXIT_FORMAL, EXIT_RESUME, EXIT_DETERMINISM, EXIT_BUDGET, EXIT_MEMBERSHIP, EXIT_LAUNCH, EXIT_ENV_STOP, EXIT_BINDING = 2, 3, 4, 5, 6, 7, 8, 9, 10


class Refused(RuntimeError):
    def __init__(self, code, message):
        super().__init__(message)
        self.code = code


class Runtime:
    pass


def only_autobot(config):
    name = config.method.model_name
    if name != AUTOBOT_MODEL_NAME:
        raise Refused(EXIT_CONFIG, 'the fixed route only takes model_name %s, found %r' % (AUTOBOT_MODEL_NAME, name))


def check_route_sources(values):
    """Before anything of UniTraj runs.  The two full initialization files are bound by SHA as evidence of what is deliberately not executed; the files that do run must be in the config's bound list."""
    root, bound = values['unitraj_root'], values['bound_source_sha256']
    bypassed, chain = {}, {}
    for rel, want in sorted(BYPASSED_INIT_SHA256.items()):
        full = os.path.join(root, rel)
        got = sha256_file(full) if os.path.exists(full) else None
        if got != want:
            raise Refused(EXIT_CONFIG, 'bypassed %s: expected %s, found %s' % (rel, want, got))
        bypassed[rel] = {'sha256': got, 'executed': False, 'note': 'deliberately not executed'}
    for rel in AUTOBOT_CHAIN_FILES:
        full = os.path.join(root, rel)
        got = sha256_file(full) if os.path.exists(full) else None
        if rel not in bound or got != bound[rel]:
            raise Refused(EXIT_CONFIG, 'bound source %s: expected %s, found %s' % (rel, bound.get(rel), got))
        chain[rel] = got
    return bypassed, chain


def install_route_packages(root):
    """unitraj.datasets and unitraj.models as packages whose only content is a search path into the bound tree.  Their __init__.py files do not run; no missing module is stood in for."""
    if root not in sys.path:
        sys.path.insert(0, root)
    if os.path.lexists(os.path.join(root, 'unitraj', '__init__.py')):  # looked for first: importing would run it
        raise Refused(EXIT_CONFIG, 'unitraj: an initialization file appeared in the bound %s' % os.path.join(root, 'unitraj'))
    unitraj = importlib.import_module('unitraj')
    problem = entry_env.unitraj_package_problem(unitraj, root)
    if problem:
        raise Refused(EXIT_CONFIG, 'unitraj: %s' % problem)
    for short in ROUTE_PACKAGES:
        name, directory = 'unitraj.' + short, os.path.join(root, 'unitraj', short)
        if not entry_env._really_inside(root, directory):
            raise Refused(EXIT_CONFIG, '%s: search path %s is not the bound one: it leads out of the root' % (name, directory))
        module = sys.modules.get(name)
        if module is None:
            spec = importlib.machinery.ModuleSpec(name, None, is_package=True)
            spec.submodule_search_locations = [directory]
            module = importlib.util.module_from_spec(spec)
            sys.modules[name] = module
            setattr(unitraj, short, module)
        problem = entry_env.package_path_problem(module, directory)
        if problem:
            raise Refused(EXIT_CONFIG, '%s: %s' % (name, problem))


def check_route_modules(root, bound):
    """After the imports: every UniTraj module now loaded came from a bound file in this tree, or is a package with one search path inside it.  This is the chain that really ran, with no list to trust."""
    loaded, base = {}, os.path.realpath(root)
    for name, module in sorted(sys.modules.items()):
        if module is None or not (name == 'unitraj' or name.startswith('unitraj.')):
            continue
        path = getattr(module, '__file__', None)
        if not path:
            entries = entry_env._search_path(module) or []
            if len(entries) != 1 or not entry_env._really_inside(root, entries[0]):
                raise Refused(EXIT_CONFIG, 'loaded %s has the search path %s' % (name, entries))
            continue
        real = os.path.realpath(path)
        if not entry_env._really_inside(root, path):
            raise Refused(EXIT_CONFIG, 'loaded %s from %s, outside the bound tree' % (name, path))
        rel = os.path.relpath(real, base).replace(os.sep, '/')
        if rel in BYPASSED_INIT_SHA256:
            raise Refused(EXIT_CONFIG, '%s ran, the route must not execute it' % rel)
        got = sha256_file(real)
        if bound.get(rel) != got:
            raise Refused(EXIT_CONFIG, 'bound source %s: expected %s, found %s, loaded as %s' % (rel, bound.get(rel), got, name))
        loaded[name] = {'file': rel, 'sha256': got}
    return loaded


def load_autobot_route(values):
    """The one way this entry reaches UniTraj, for T1, the later tests and real training alike.  Same dispatch and arguments as the autobot branch of upstream build_dataset and build_model; that is all
    this shows.  Numerics, forward and training are for T2-T4.  A real dependency that is missing still raises ImportError here."""
    root, bound = values['unitraj_root'], values['bound_source_sha256']
    bypassed, chain = check_route_sources(values)
    install_route_packages(root)
    dataset_class = importlib.import_module('unitraj.datasets.autobot_dataset').AutoBotDataset
    autobot_module = importlib.import_module('unitraj.models.autobot.autobot')
    model_class = autobot_module.AutoBotEgo
    loaded = check_route_modules(root, bound)
    try:
        lr_adapter = entry_lr_adapter.install(autobot_module, values.get('multistep_lr_adapter', entry_lr_adapter.ADAPTER_NONE))
    except entry_lr_adapter.AdapterRefused as exc:
        raise Refused(EXIT_CONFIG, str(exc))

    def build_dataset(config, val=False):
        only_autobot(config)
        return dataset_class(config=config, is_validation=val)

    def build_model(config):
        only_autobot(config)
        return model_class(config=config)

    record = {'model_name': AUTOBOT_MODEL_NAME, 'bypassed_init': bypassed, 'chain': chain, 'loaded': loaded, 'lr_adapter': lr_adapter,
              'scope': 'dispatch and constructor arguments match the upstream autobot branch; numerics, forward and training are not shown here'}
    return record, build_dataset, build_model


def load_runtime(values):
    """Heavy imports happen only here, after every configuration refusal has had its chance."""
    root = values['unitraj_root']
    if root not in sys.path:
        sys.path.insert(0, root)
    rt = Runtime()
    rt.np = importlib.import_module('numpy')
    rt.torch = importlib.import_module('torch')
    rt.pl = importlib.import_module('pytorch_lightning')
    rt.OmegaConf = importlib.import_module('omegaconf').OmegaConf
    rt.route_record, rt.build_dataset, rt.build_model = load_autobot_route(values)
    rt.CheckpointBase = importlib.import_module('pytorch_lightning.callbacks').Checkpoint
    rt.CallbackBase = importlib.import_module('pytorch_lightning.callbacks').Callback
    rt.CheckpointIO = importlib.import_module('pytorch_lightning.plugins.io').CheckpointIO
    rt.DataLoader = importlib.import_module('torch.utils.data').DataLoader
    rt.Subset = importlib.import_module('torch.utils.data').Subset
    return rt


def check_bound_sources(values):
    """base_dataset must be the production-bound file; the other sources must match what the config binds."""
    module = sys.modules.get('unitraj.datasets.base_dataset')
    path = getattr(module, '__file__', None)
    if not path or sha256_file(path) != BASE_DATASET_SHA256:
        raise Refused(EXIT_CONFIG, 'loaded base_dataset is not the bound c190bd89…: %s' % path)
    shas = {'base_dataset.py': BASE_DATASET_SHA256}
    for rel, want in sorted(values['bound_source_sha256'].items()):
        full = os.path.join(values['unitraj_root'], rel)
        got = sha256_file(full) if os.path.exists(full) else None
        if got != want:
            raise Refused(EXIT_CONFIG, 'bound source %s: expected %s, found %s' % (rel, want, got))
        shas[rel] = got
    return shas


def per_device_batch(values):
    devices = values['devices']
    return max(values['train_batch_size'] // (devices if type(devices) is int else len(devices)), 1)  # upstream train.py line 27; on cpu devices is the count


def build_loader(rt, values, tracking, sample_indices, generator):
    dataset = tracking if sample_indices is None else rt.Subset(tracking, sample_indices)
    # persistent_workers stays off: worker RNG is rebuilt from the generator-drawn base seed at each iterator.
    return rt.DataLoader(dataset, batch_size=per_device_batch(values), num_workers=values['load_num_workers'],
                         shuffle=values['train_shuffle'], drop_last=values['drop_last'], collate_fn=tracking.collate,
                         generator=generator, persistent_workers=False)
CPU_EOF
cat > "$R/entry_environment.py" <<'CPU_EOF'
def _inside(base, path):
    return os.path.normcase(os.path.abspath(path)).startswith(os.path.normcase(os.path.abspath(base)) + os.sep)


def _really_inside(base, path):
    """Both the path as loaded and what it resolves to: a link in the root that leads out is outside."""
    return _inside(base, path) and _inside(os.path.realpath(base), os.path.realpath(path))


def _search_path(module):
    path = getattr(module, '__path__', None)
    return None if path is None else [str(p) for p in path]


def _same_directory(a, b):
    """As written and as resolved: a link that leads elsewhere is not the same directory."""
    return os.path.normcase(os.path.abspath(a)) == os.path.normcase(os.path.abspath(b)) and os.path.normcase(os.path.realpath(a)) == os.path.normcase(os.path.realpath(b))


def package_path_problem(module, directory):
    """A package with no initialization file of its own: its search path must be exactly the one named directory.  No __file__ is expected and none is made up."""
    if getattr(module, '__file__', None):
        return 'has the file %s, expected no initialization file' % module.__file__
    entries = _search_path(module)
    if not entries:
        return 'has an empty search path'
    if len(entries) != 1:
        return 'has several search paths: %s' % entries
    if not _same_directory(entries[0], directory):
        return 'search path %s is not the bound %s' % (entries[0], directory)
    return None


def unitraj_package_problem(module, unitraj_root):
    """The bound tree has no unitraj/__init__.py, so `unitraj` is a namespace package; an empty __file__ alone says nothing either way."""
    directory = os.path.join(unitraj_root, 'unitraj')
    if os.path.lexists(os.path.join(directory, '__init__.py')):
        return 'an initialization file appeared in the bound %s' % directory
    if not _really_inside(unitraj_root, directory):
        return 'search path %s is not the bound %s: it leads out of the root' % (directory, directory)
    return package_path_problem(module, directory)
CPU_EOF
cat > "$R/entry_site.py" <<'CPU_EOF'
ACCEPTED_PTH = ('__editable__.metadrive_simulator-0.4.3.pth', '__editable__.scenarionet-0.0.1.pth',
                '_cuda_bindings_redirector.pth', 'distutils-precedence.pth')  # 13:38 point 2; CL92 L7-L10


class LaunchRefused(RuntimeError):
    pass


def sha256_file(path):
    digest = hashlib.sha256()
    with open(path, 'rb') as handle:
        for block in iter(lambda: handle.read(1 << 20), b''):
            digest.update(block)
    return digest.hexdigest()


def check_pth(bindings):
    """Exactly the four accepted files, each by SHA; a fifth or a changed one stops the launch."""
    purelib, files = bindings.get('purelib'), bindings.get('files')
    if not isinstance(purelib, str) or not isinstance(files, dict) or set(files) != set(ACCEPTED_PTH):
        raise LaunchRefused('site_pth_bindings must bind the purelib and exactly %s' % (ACCEPTED_PTH,))
    if not os.path.isdir(purelib):
        raise LaunchRefused('purelib is not a directory: %s' % purelib)
    found = sorted(n for n in os.listdir(purelib) if n.endswith('.pth'))
    if found != sorted(ACCEPTED_PTH):
        raise LaunchRefused('.pth files in purelib differ from the accepted four: %s' % found)
    out = {}
    for name, want in sorted(files.items()):
        path = os.path.join(purelib, name)
        got = sha256_file(path)
        if got != want:
            raise LaunchRefused('%s: expected %s, found %s' % (name, want, got))
        out[name] = {'path': path, 'sha256': got}
    return {'purelib': purelib, 'files': out, 'policy': 'normal_site'}
CPU_EOF
cat > "$R/fixture_recipe.py" <<'CPU_EOF'
def sha(raw):
    return hashlib.sha256(raw).hexdigest()


def digest_file(path):
    return sha(Path(path).read_bytes())


def canonical(obj):
    return (json.dumps(obj, indent=2, sort_keys=True) + "\n").encode()


def equal(field, observed, expected):
    print(json.dumps({"field": field, "observed": observed, "expected": expected}, sort_keys=True), flush=True)
    if observed != expected:
        raise ValueError(f"unexpected {field}")


def write_new(path, data):
    with path.open("xb") as f:
        f.write(data)


def create_fixture(root, h5py, np, spec, *, omit_key=False):
    root.mkdir(parents=True)
    rows = [f"lab-synthetic-{index:03}" for index in range(spec["examples"])]
    file = root / "0.h5"
    with h5py.File(file, "x") as h5:
        for index, name in enumerate(rows):
            group = h5.create_group(name)
            for key, (shape, datatype) in spec["schema_sample"].items():
                if omit_key and index == 0 and key == "center_objects_type":
                    continue
                if key == "scenario_id":
                    data = np.asarray(f"synthetic-{index:03}".encode(), dtype=datatype)
                else:
                    fill = index / 128 if key in ("obj_trajs", "center_gt_trajs") else int("mask" in key or key == "center_gt_final_valid_idx")
                    data = np.full(shape, fill, dtype=datatype)
                group.create_dataset(key, data=data)
    listing = {key: {"h5_path": file.as_posix()} for key in rows}
    write_new(root / "file_list.pkl", pickle.dumps(listing, protocol=4))
    return file, rows


def fixture_manifests(parts, folder, file, keys):
    artifact = digest_file(file)
    root = {"root_id": "lab-synthetic-cache", "artifact_sha256": artifact,
            "h5_dir": file.parent.as_posix(), "h_count": len(keys)}
    basis = folder / "synthetic_basis.json"
    write_new(basis, canonical({"origin": "pure synthetic", "scope": "CPU fixture only",
                               "approval": None, "artifact_sha256": artifact}))
    roots = [dict(root, h5_name="0.h5", file_list_sha256=digest_file(file.parent / "file_list.pkl"),
                  acceptance={"state": "ACCEPTED", "basis": {"path": basis.as_posix(), "sha256": digest_file(basis)}})]
    expected = [dict(root_id=root["root_id"], artifact_sha256=artifact, h5_name="0.h5", record_key=k) for k in keys]
    frozen = folder / "synthetic_membership.jsonl"
    frozen_roots = folder / "synthetic_frozen_roots.json"
    write_new(frozen, parts.manifest_bytes(expected))
    write_new(frozen_roots, canonical({"roots": roots, "scope": "CPU fixture only"}))
    bindings = {"frozen_h_manifest": {"path": frozen.as_posix(), "sha256": digest_file(frozen)},
                "frozen_root_record": {"path": frozen_roots.as_posix(), "sha256": digest_file(frozen_roots)},
                "production_authority": None}
    write_new(folder / "synthetic_bindings.json", canonical(bindings))
    return root, bindings
CPU_EOF
cat > "$R/entry_samples.py" <<'CPU_EOF'
#!/usr/bin/env python3
"""CL v0.94 sample identity manifest (membership) and per-epoch exposure (consumption): two separate layers (1357 line 24).

Identity = root_id + artifact_sha256 + h5 file name + record key.  The record key is data_loaded_keys[idx]
(base_dataset.py lines 108 and 503), which is the H5 group name written at line 138.  Line 98 merges roots with
dict.update, so two roots sharing a key would silently collapse: membership is therefore checked root by root."""
import collections
import hashlib
import json
import math
import os
import posixpath  # rev11: the mapped paths are the target host's POSIX paths

ROW_KEYS = ('root_id', 'artifact_sha256', 'h5_name', 'record_key')
ACCEPTED_ROOT_STATES = ('COMMITTED', 'ACCEPTED')  # a CLOSED_RESIDUAL root is not training input (server plan section 0)


class ManifestError(RuntimeError):
    pass


def canonical_row(row):
    return json.dumps({k: row[k] for k in ROW_KEYS}, sort_keys=True, separators=(',', ':'), ensure_ascii=False)


def manifest_bytes(rows):
    """Fixed serialization: one canonical JSON object per line, UTF-8, LF, in dataset index order."""
    return ''.join(canonical_row(r) + '\n' for r in rows).encode('utf-8')


def manifest_sha256(rows):
    return hashlib.sha256(manifest_bytes(rows)).hexdigest()


def build_manifest(dataset, roots):
    """Read identities from the dataset as built; a sample whose H5 file is in no bound root is an error."""
    by_dir = {os.path.normcase(os.path.normpath(r['h5_dir'])): r for r in roots}
    rows = []
    for key in dataset.data_loaded_keys:
        h5_path = dataset.data_loaded[key]['h5_path']
        root = by_dir.get(os.path.normcase(os.path.normpath(os.path.dirname(h5_path))))
        if root is None:
            raise ManifestError('sample %s comes from %s, which is not a bound root' % (key, h5_path))
        rows.append({'root_id': root['root_id'], 'artifact_sha256': root['artifact_sha256'],
                     'h5_name': os.path.basename(h5_path), 'record_key': key})
    return rows


def map_h5_paths(dataset, roots, mapping):
    """rev11, RULINGS_2026-11-10_0100 point 1: after the dataset is built, swap the h5_path prefix in memory; file_list.pkl stays as it is.
    None (243) does nothing at all and returns None.  Otherwise returns a record whose problems refuse the run: every sample mapped from the
    old prefix, each root mapped exactly |H| times, every mapped path equal to its bound h5_dir/0.h5, and no path left on the old prefix."""
    if mapping is None:
        return None
    old, new = mapping['from_prefix'], mapping['to_prefix']
    targets = {posixpath.join(r['h5_dir'], '0.h5'): r['root_id'] for r in roots}
    mapped = collections.Counter()
    problems = []
    for key in dataset.data_loaded_keys:
        info = dataset.data_loaded[key]
        path = info['h5_path']
        if path.startswith(old + '/'):
            path = new + path[len(old):]
            info['h5_path'] = path
            root_id = targets.get(path)
            if root_id is None:
                problems.append('sample %s maps to %s, not the h5_dir/0.h5 of any bound root' % (key, path))
            else:
                mapped[root_id] += 1
        else:
            problems.append('sample %s opens %s, not under the old prefix %s' % (key, path, old))
        if len(problems) > 20:
            break
    for root in roots:
        if mapped[root['root_id']] != root['h_count']:
            problems.append('%s: %d samples mapped, |H| is %d' % (root['root_id'], mapped[root['root_id']], root['h_count']))
    left = sum(1 for key in dataset.data_loaded_keys if dataset.data_loaded[key]['h5_path'].startswith(old))
    if left:
        problems.append('%d paths still start with the old prefix %s' % (left, old))
    return {'from_prefix': old, 'to_prefix': new, 'mapped_per_root': dict(sorted(mapped.items())), 'old_prefix_left': left, 'problems': problems}


def check_read_binding(dataset, roots, frozen_roots, sha256_file):
    """The opened file, the artifact identity, the acceptance basis and the SHA, tied together (23:14 point 5; section 4.6).

    The inputs are the frozen record's root list and SHAs.  A matching path string or a well-formed SHA string proves nothing
    alone, so the actual bytes are hashed.  Only the layout CL92 read is taken: one h5 file and one file_list.pkl per root.
    Returns problems.  `file_list.pkl` content and h5_path on the server are first read for real by test T3."""
    problems = []
    by_id = {r.get('root_id'): r for r in frozen_roots}
    used = collections.defaultdict(set)
    bound = {os.path.normcase(os.path.normpath(r['h5_dir'])): r for r in roots}
    for key in dataset.data_loaded_keys:
        path = dataset.data_loaded[key]['h5_path']
        root = bound.get(os.path.normcase(os.path.normpath(os.path.dirname(path))))
        if root is None:
            problems.append('sample %s opens %s, in no bound root' % (key, path))
            continue
        used[root['root_id']].add(path)
    for root in roots:
        root_id = root['root_id']
        frozen = by_id.get(root_id)
        if frozen is None:
            problems.append('%s: not in the frozen root record' % root_id)
            continue
        if frozen.get('artifact_sha256') != root['artifact_sha256']:
            problems.append('%s: artifact identity differs between the config and the frozen record' % root_id)
        acceptance = frozen.get('acceptance') or {}
        if acceptance.get('state') not in ACCEPTED_ROOT_STATES:
            problems.append('%s: acceptance state %r is not usable: settled billing is not acceptance' % (root_id, acceptance.get('state')))
        basis = acceptance.get('basis') or {}
        if not basis.get('path') or not os.path.exists(basis['path']) or sha256_file(basis['path']) != basis.get('sha256'):
            problems.append('%s: acceptance basis does not match its bound SHA' % root_id)
        expected = os.path.join(root['h5_dir'], str(frozen.get('h5_name')))
        opened = used.get(root_id, set())
        if {os.path.normcase(os.path.normpath(p)) for p in opened} != {os.path.normcase(os.path.normpath(expected))}:
            problems.append('%s: opened files %s, frozen record names only %s' % (root_id, sorted(opened), expected))
        if not os.path.exists(expected):
            problems.append('%s: %s does not exist' % (root_id, expected))
        elif sha256_file(expected) != frozen.get('artifact_sha256'):
            problems.append('%s: bytes of %s differ from the frozen SHA' % (root_id, expected))
        listing = os.path.join(root['h5_dir'], 'file_list.pkl')
        if not os.path.exists(listing) or sha256_file(listing) != frozen.get('file_list_sha256'):
            problems.append('%s: file_list.pkl differs from the frozen SHA' % root_id)
    return problems


def parse_manifest(data):
    rows = []
    for line in data.decode('utf-8').splitlines():
        row = json.loads(line)
        if set(row) != set(ROW_KEYS):
            raise ManifestError('manifest row has fields %s' % sorted(row))
        rows.append(row)
    return rows


def check_membership(rows, frozen_rows, roots):
    """No missing, extra or repeated sample, per root and globally, and count = sum(|H|) (1403 line 24)."""
    problems = []
    expected_total = sum(r['h_count'] for r in roots)
    declared = {r['root_id']: r['h_count'] for r in roots}
    actual_by_root = collections.defaultdict(collections.Counter)
    frozen_by_root = collections.defaultdict(collections.Counter)
    for row in rows:
        actual_by_root[row['root_id']][canonical_row(row)] += 1
    for row in frozen_rows:
        frozen_by_root[row['root_id']][canonical_row(row)] += 1
    for root_id in sorted(set(actual_by_root) | set(frozen_by_root) | set(declared)):
        actual, frozen = actual_by_root[root_id], frozen_by_root[root_id]
        missing = list((frozen - actual).elements())
        extra = list((actual - frozen).elements())
        repeated = [k for k, n in actual.items() if n > 1]
        if missing:
            problems.append('%s: %d missing, first %s' % (root_id, len(missing), missing[0]))
        if extra:
            problems.append('%s: %d extra, first %s' % (root_id, len(extra), extra[0]))
        if repeated:
            problems.append('%s: %d repeated, first %s' % (root_id, len(repeated), repeated[0]))
        count = sum(actual.values())
        if root_id not in declared:
            problems.append('%s: root is not bound' % root_id)
        elif count != declared[root_id]:
            problems.append('%s: count %d != |H| %d' % (root_id, count, declared[root_id]))
    if len(rows) != expected_total:
        problems.append('global count %d != sum |H| %d' % (len(rows), expected_total))
    if len(frozen_rows) != expected_total:
        problems.append('frozen manifest has %d rows, sum |H| is %d' % (len(frozen_rows), expected_total))
    return problems


class IdentityTrackingDataset:
    """Carry the dataset index through the loader without touching the record (no agent or slot change, 1357 line 19)."""

    def __init__(self, dataset):
        self.dataset = dataset

    def __len__(self):
        return len(self.dataset)

    def __getitem__(self, idx):
        return idx, self.dataset[idx]

    def collate(self, items):
        batch = self.dataset.collate_fn([record for _idx, record in items])
        batch['cl89_sample_indices'] = [int(idx) for idx, _record in items]
        return batch


class ExposureRecorder:
    """One line per training step, written when the step starts: prefetched batches never reach this (note line 28)."""

    def __init__(self, directory, rank, files):
        self.path = os.path.join(directory, 'exposure_rank%d.jsonl' % rank)
        self.rank = rank
        self.files = files

    def record(self, epoch, batch_idx, global_step, indices):
        self.files.append_row(self.path, {'epoch': epoch, 'batch_idx': batch_idx, 'global_step': global_step,
                                          'rank': self.rank, 'indices': list(indices)})


def read_exposure(paths):
    rows = []
    for path in paths:
        with open(path, encoding='utf-8') as handle:
            rows.extend(json.loads(line) for line in handle)
    return rows


def aggregate_exposure(rows):
    """Use counts per rank and globally for each epoch, plus each rank's actual sequence."""
    per_rank = collections.defaultdict(lambda: collections.defaultdict(collections.Counter))
    glob = collections.defaultdict(collections.Counter)
    sequences = collections.defaultdict(lambda: collections.defaultdict(list))
    for row in sorted(rows, key=lambda r: (r['epoch'], r['rank'], r['batch_idx'])):
        for idx in row['indices']:
            per_rank[row['rank']][row['epoch']][idx] += 1
            glob[row['epoch']][idx] += 1
        sequences[row['rank']][row['epoch']].extend(row['indices'])
    return {'per_rank': {r: {e: dict(c) for e, c in v.items()} for r, v in per_rank.items()},
            'global': {e: dict(c) for e, c in glob.items()},
            'sequences': {r: dict(v) for r, v in sequences.items()}}


def expected_rank_sequences(order, num_replicas, sampler_drop_last, batch_size, loader_drop_last):
    """The index sequence each rank must consume: DistributedSampler padding, then the loader's drop_last."""
    n = len(order)
    if sampler_drop_last:
        total = (n // num_replicas) * num_replicas
        padded = list(order[:total])
    else:
        total = int(math.ceil(n / num_replicas)) * num_replicas
        padded = list(order)
        while len(padded) < total:
            padded.extend(order[:total - len(padded)])
    out = []
    for rank in range(num_replicas):
        seq = padded[rank:total:num_replicas]
        if loader_drop_last:
            seq = seq[:(len(seq) // batch_size) * batch_size]
        out.append(seq)
    return out


def distributed_order(n, seed, epoch, shuffle, torch):
    """Replay torch DistributedSampler's permutation (checked against the real class in tests; server version pending)."""
    if not shuffle:
        return list(range(n))
    generator = torch.Generator()
    generator.manual_seed(seed + epoch)
    return torch.randperm(n, generator=generator).tolist()


def reconcile_exposure(sequence_by_rank, rule, n):
    """Compare one epoch's actual consumption with the frozen sampler rule, sample by sample (1403 line 25).

    rule: sampler = sequential | random | distributed; batch_size; loader_drop_last; num_replicas; sampler_drop_last;
    order = the epoch's index order where it is known.  A random sampler without a recorded order can only be checked
    by counts, which the result says."""
    problems = []
    kind = rule['sampler']
    batch_size, drop = rule['batch_size'], rule['loader_drop_last']
    replicas = rule.get('num_replicas', 1)
    order = rule.get('order')
    if kind == 'sequential':
        order = list(range(n))
    if kind == 'distributed' and order is None:
        return {'level': 'none', 'problems': ['distributed rule needs the epoch order']}
    if order is not None:
        expected = expected_rank_sequences(order, replicas, rule.get('sampler_drop_last', False), batch_size, drop)
        for rank in range(replicas):
            actual, want = sequence_by_rank.get(rank, []), expected[rank]
            if actual != want:
                pos = next((i for i, (a, b) in enumerate(zip(actual, want)) if a != b), min(len(actual), len(want)))
                problems.append('rank %d differs at position %d: actual %s, rule %s (lengths %d, %d)' % (
                    rank, pos, actual[pos:pos + 1], want[pos:pos + 1], len(actual), len(want)))
        want_counts = collections.Counter(i for seq in expected for i in seq)
        have_counts = collections.Counter(i for seq in sequence_by_rank.values() for i in seq)
        for idx in sorted(set(want_counts) | set(have_counts)):
            if want_counts[idx] != have_counts[idx]:
                problems.append('sample %d: used %d times, rule says %d' % (idx, have_counts[idx], want_counts[idx]))
                break
        return {'level': 'sequence', 'problems': problems}
    consumed = collections.Counter(i for seq in sequence_by_rank.values() for i in seq)
    total = (n // batch_size) * batch_size if drop else n
    if sum(consumed.values()) != total:
        problems.append('consumed %d samples, rule says %d' % (sum(consumed.values()), total))
    for idx, count in consumed.items():
        if count != 1 or not 0 <= idx < n:
            problems.append('sample %d: used %d times, rule says at most once' % (idx, count))
            break
    return {'level': 'count_only', 'problems': problems}


def describe_sampler(loader):
    """What the loader really uses; Lightning may have replaced the sampler, so this is read after setup."""
    sampler = getattr(loader, 'sampler', None)
    batch_sampler = getattr(loader, 'batch_sampler', None)
    return {'loader_class': type(loader).__name__,
            'sampler_class': '%s.%s' % (type(sampler).__module__, type(sampler).__name__),
            'batch_sampler_class': '%s.%s' % (type(batch_sampler).__module__, type(batch_sampler).__name__),
            'sampler_shuffle': getattr(sampler, 'shuffle', None),
            'sampler_drop_last': getattr(sampler, 'drop_last', None),
            'sampler_num_replicas': getattr(sampler, 'num_replicas', None),
            'sampler_seed': getattr(sampler, 'seed', None),
            'loader_drop_last': getattr(loader, 'drop_last', None),
            'batch_size': getattr(loader, 'batch_size', None),
            'num_workers': getattr(loader, 'num_workers', None),
            'persistent_workers': getattr(loader, 'persistent_workers', None),
            'has_generator': getattr(loader, 'generator', None) is not None,
            'has_set_epoch': callable(getattr(sampler, 'set_epoch', None))}
CPU_EOF
cat > "$R/entry_determinism.py" <<'CPU_EOF'
#!/usr/bin/env python3
"""CL v0.94 strict determinism, seeding, whitelisted environment record and the shuffle-order trace.

Nothing here falls back to a warning: an unsupported operation is the user's stop rule (1403 line 9, 1409 line 22).
torch / numpy are passed in by the caller, so importing this module loads neither.  No function here touches
torch.cuda; CUDA RNG handling sits in entry_checkpoint and only runs when the trainer's device really is cuda."""
import hashlib
import os
import random
import sys

# Approval note line 19: only these names are read, an unset name is recorded as unset, and nothing else is exported.
ENV_WHITELIST = (
    'CUBLAS_WORKSPACE_CONFIG', 'CUDA_DEVICE_ORDER', 'CUDA_LAUNCH_BLOCKING', 'CUDA_VISIBLE_DEVICES',
    'HYDRA_FULL_ERROR', 'KMP_AFFINITY', 'LC_ALL', 'LD_LIBRARY_PATH', 'MKL_NUM_THREADS', 'MKL_THREADING_LAYER',
    'NUMEXPR_NUM_THREADS', 'OMP_NUM_THREADS', 'OPENBLAS_NUM_THREADS', 'PL_GLOBAL_SEED', 'PL_SEED_WORKERS',
    'PYTHONHASHSEED', 'PYTHONPATH', 'PYTORCH_CUDA_ALLOC_CONF', 'TMPDIR', 'TZ', 'WANDB_MODE',
)
BOUND_SHUFFLE_FILE = 'base_dataset.py'
BOUND_SHUFFLE_LINE = 528
BOUND_SHUFFLE_FUNCTION = 'get_data_list'


class DeterminismRefused(RuntimeError):
    pass


def snapshot_env(environ=None):
    environ = os.environ if environ is None else environ
    out = {}
    for name in ENV_WHITELIST:
        out[name] = {'state': 'set', 'value': environ[name]} if name in environ else {'state': 'unset'}
    return out


def check_required_env(required, environ=None):
    """Compare only: the launcher constrained these before the interpreter started (13:20 point 4).  The entry runs this ahead
    of its heavy imports, so it is no longer a check made after the fact, and it still sets nothing."""
    environ = os.environ if environ is None else environ
    missing = [name for name in required if name not in ENV_WHITELIST]
    if missing:
        raise DeterminismRefused('required env outside the whitelist cannot be recorded: %s' % missing)
    wrong = {name: environ.get(name) for name, value in required.items() if environ.get(name) != value}
    if wrong:
        raise DeterminismRefused('required process env differs: %s' % sorted(wrong))


def enable_strict_determinism(torch):
    torch.use_deterministic_algorithms(True, warn_only=False)
    torch.backends.cudnn.deterministic = True
    torch.backends.cudnn.benchmark = False
    assert_strict(torch)


def assert_strict(torch):
    """Read the flags back; Lightning or a later import must not have downgraded them."""
    if not torch.are_deterministic_algorithms_enabled():
        raise DeterminismRefused('deterministic algorithms are not enabled')
    if torch.is_deterministic_algorithms_warn_only_enabled():
        raise DeterminismRefused('deterministic algorithms were downgraded to warn_only')
    if torch.backends.cudnn.benchmark or not torch.backends.cudnn.deterministic:
        raise DeterminismRefused('cudnn flags are not deterministic')


def numpy_state_sha(np):
    name, keys, pos, has_gauss, cached = np.random.get_state()
    digest = hashlib.sha256()
    digest.update(repr((name, int(pos), int(has_gauss), float(cached).hex())).encode())
    digest.update(keys.tobytes())
    return digest.hexdigest()


def python_state_sha():
    return hashlib.sha256(repr(random.getstate()).encode()).hexdigest()


def torch_state_sha(torch):
    return hashlib.sha256(torch.get_rng_state().numpy().tobytes()).hexdigest()


def seed_all(seed, torch, np, pl):
    """Python, numpy, torch and Lightning's worker seeding, before any dataset is built (1357 line 24)."""
    random.seed(seed)
    np.random.seed(seed)
    torch.manual_seed(seed)
    pl.seed_everything(seed, workers=True)
    return {'seed': seed, 'python_state_sha256': python_state_sha(), 'numpy_state_sha256': numpy_state_sha(np),
            'torch_state_sha256': torch_state_sha(torch)}


class ShuffleTrace:
    """Record every np.random.shuffle made while the dataset is built.

    Setting a seed once does not bind the call order (1357 line 24).  The trace records caller, length and the numpy
    state on both sides, which binds the order base_dataset.py line 528 consumes numpy randomness in.  It wraps the
    function object for the duration of the build only and changes no source file (deviation D-16)."""

    def __init__(self, np):
        self.np = np
        self.calls = []
        self._real = None

    def __enter__(self):
        self._real = self.np.random.shuffle

        def traced(x):
            frame = sys._getframe(1)
            row = {'file': os.path.basename(frame.f_code.co_filename), 'line': frame.f_lineno,
                   'function': frame.f_code.co_name, 'length': len(x), 'state_before': numpy_state_sha(self.np)}
            result = self._real(x)
            row['state_after'] = numpy_state_sha(self.np)
            self.calls.append(row)
            return result

        self.np.random.shuffle = traced
        return self

    def __exit__(self, *exc):
        self.np.random.shuffle = self._real
        return False


def verify_shuffle_trace(calls, expected_lengths):
    """One bound call per training root, in root order, with no numpy consumption between roots."""
    problems = []
    if len(calls) != len(expected_lengths):
        problems.append('expected %d shuffle calls, one per root, saw %d' % (len(expected_lengths), len(calls)))
    for i, row in enumerate(calls):
        where = (row['file'], row['line'], row['function'])
        if where != (BOUND_SHUFFLE_FILE, BOUND_SHUFFLE_LINE, BOUND_SHUFFLE_FUNCTION):
            problems.append('shuffle call %d came from %s' % (i, where))
        if i < len(expected_lengths) and row['length'] != expected_lengths[i]:
            problems.append('shuffle call %d covered %d samples, root has %d' % (i, row['length'], expected_lengths[i]))
        if i and calls[i - 1]['state_after'] != row['state_before']:
            problems.append('numpy randomness was consumed between shuffle calls %d and %d' % (i - 1, i))
    return problems
CPU_EOF
cat > "$R/entry_lr_adapter.py" <<'CPU_EOF'
"""CL v0.98 note 2875e012... point 1: the MultiStepLR keyword adapter, one implementation for the tests and the formal entry alike.

Upstream autobot.py lines 388-389 pass verbose=True; the server's torch 2.11 MultiStepLR has no such parameter.  This replaces only the
name MultiStepLR inside the autobot module, drops only the keyword verbose, and hands every other argument unchanged to the real class,
whose object is what comes back.  No upstream file changes, torch's class stays as it is, any other argument error is torch's to raise.
Milestones, gamma, last_epoch and state save and restore are the real class's.  This fixes an interface mismatch: it does not show that
training on this torch equals training on a version that took verbose, and it is no approval of formal training."""
import importlib

ADAPTER_NONE = 'none'
ADAPTER_DROP_VERBOSE = 'drop_verbose_keyword_v1'
ADAPTERS = (ADAPTER_NONE, ADAPTER_DROP_VERBOSE)
LR_SCHEDULER_MODULE = 'torch.optim.lr_scheduler'


class AdapterRefused(RuntimeError):
    """The name to adapt is not what this adapter was written for, or the configured value is unknown."""


def drop_verbose_keyword(real_class):
    def adapted(optimizer, *args, **kwargs):
        kwargs.pop('verbose', None)
        return real_class(optimizer, *args, **kwargs)
    adapted.adapts = real_class
    return adapted


def install(autobot_module, mode):
    """Called after the route's source checks.  Returns the record for the run; with none nothing is touched."""
    if mode == ADAPTER_NONE:
        return {'mode': ADAPTER_NONE, 'replaced': False}
    if mode != ADAPTER_DROP_VERBOSE:
        raise AdapterRefused('unknown multistep_lr_adapter %r' % (mode,))
    real_class = importlib.import_module(LR_SCHEDULER_MODULE).MultiStepLR
    current = getattr(autobot_module, 'MultiStepLR', None)
    if current is real_class:
        autobot_module.MultiStepLR = drop_verbose_keyword(real_class)
    elif getattr(current, 'adapts', None) is not real_class:  # the same adapter already in place is a second route load of one process
        raise AdapterRefused('%s.MultiStepLR is not the real torch class' % autobot_module.__name__)
    return {'mode': ADAPTER_DROP_VERBOSE, 'replaced': True, 'name': autobot_module.__name__ + '.MultiStepLR', 'dropped_keyword': 'verbose',
            'real_class': '%s.%s' % (real_class.__module__, real_class.__qualname__)}
CPU_EOF
cat > "$R/input.json" <<'CPU_EOF'
{
  "authority": {
    "path": "D:/Codex/2026-10-23/task-5/RULING_CL417_241_NATIVE_CPU_RETEST_r2.md",
    "sha256": "64d4532d8a24d78bcb2d04da3f5cbfa050ebf5375e3c878303c85b86a58c78c5"
  },
  "contract": {
    "bound_source_sha256": {
      "unitraj/configs/config.yaml": "d26a1f3fa61130ccc8af1c6e69730dea730ad329347257bc06dc4325cbbb6b2b",
      "unitraj/configs/method/autobot.yaml": "df0d98e9554f4d3b0e923e6f021397a6b6c774e47edfef389af3abd074b4ad82",
      "unitraj/datasets/__init__.py": "0e80f3215659857ea89608bbacfd5a1917e890d8a0bd28997efea3eaac065485",
      "unitraj/datasets/autobot_dataset.py": "620f04d3a80dbb66d6c17bd49f2ec09a80d3c735a2034c20392e14e7b8084a41",
      "unitraj/datasets/base_dataset.py": "c190bd89a2dfbe9f278f4bfbd3b906810d5f37ff4bb8c66ba7ff2fa9de9701d3",
      "unitraj/datasets/common_utils.py": "f26f3866d4058beea7f5f139db572ca0cfdda748b6950f6ae546852876ff1e7a",
      "unitraj/datasets/types.py": "ba69838632f0068e486619a5f692c7cf04c2ae57b5d4d17261163fed2a36d850",
      "unitraj/models/__init__.py": "b9f44e55ab7cf669c2e82d8c6d28092249593f34503b45c56cb9b4eeacb7e120",
      "unitraj/models/autobot/__init__.py": "e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855",
      "unitraj/models/autobot/autobot.py": "ab3e1f1ef9b6859536c90eb6d817a854dd25780f3cc9b27f86cf0c22cb24a431",
      "unitraj/models/base_model/__init__.py": "e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855",
      "unitraj/models/base_model/base_model.py": "86ff41e6f2826fa075c4543ca590658ca7c0792dd1d7b20f5e3424c15fde2e65",
      "unitraj/train.py": "0deb418f88847c1cddd04e630124f66c94b258787a1009842f6a2ff8d2fa03e3",
      "unitraj/utils/__init__.py": "e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855",
      "unitraj/utils/utils.py": "a1e36373ad8509ecbf40999323375c9ecc7017962d60b7f7fd197a3d0ad0523a",
      "unitraj/utils/visualization.py": "55b79348239c39584f79ebde3be220ab4757c659ffe7ec919da517e94c97fe80"
    },
    "multistep_lr_adapter": "drop_verbose_keyword_v1",
    "site_pth_bindings": {
      "files": {
        "__editable__.metadrive_simulator-0.4.3.pth": "86a1330a188f0fd6b2e5dcbd22cf89f5ce51de77e8cbdcdeda20bed3f0079b97",
        "__editable__.scenarionet-0.0.1.pth": "95ac7af33b6c43de554f70b98cc78a02294eb8fdc58b6ddd542243b02e4cd138",
        "_cuda_bindings_redirector.pth": "28d86507e791da835cf8b9dd21fe98b579b77b3ca27e3ad27bae6239bc94f769",
        "distutils-precedence.pth": "2638ce9e2500e572a5e0de7faed6661eb569d1b696fcba07b0dd223da5f5d224"
      },
      "purelib": "/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/lib/python3.10/site-packages"
    },
    "unitraj_root": "/mnt/evo/thsxw/unitraj_av2_v1/isolation/task_E_read_acceptance_v0_10/source/UniTraj_dea7c744_worker_patch"
  },
  "fixture": {
    "batch": 128,
    "drop_last": false,
    "examples": 512,
    "schema_sample": {
      "center_gt_final_valid_idx": [
        [],
        "int64"
      ],
      "center_gt_trajs": [
        [
          2,
          4
        ],
        "float32"
      ],
      "center_gt_trajs_mask": [
        [
          2
        ],
        "bool"
      ],
      "center_objects_type": [
        [],
        "int64"
      ],
      "map_polylines": [
        [
          2,
          3,
          7
        ],
        "float32"
      ],
      "map_polylines_mask": [
        [
          2,
          3
        ],
        "bool"
      ],
      "obj_trajs": [
        [
          2,
          4,
          29
        ],
        "float32"
      ],
      "obj_trajs_mask": [
        [
          2,
          4
        ],
        "bool"
      ],
      "scenario_id": [
        [],
        "S16"
      ],
      "track_index_to_predict": [
        [],
        "int64"
      ]
    },
    "seed": 20261007,
    "train_shuffle": false,
    "workers": 4
  },
  "package_identity": {
    "metadrive": {
      "metadata_version": "0.4.3",
      "path": "/mnt/evo/thsxw/unitraj_av2_v1/repos/MetaDrive/metadrive/__init__.py",
      "sha256": "ca707531ce36f05447e5c89f4507398bfcb11c907b8f613f5849212ba3b50524"
    },
    "scenarionet": {
      "metadata_version": "0.0.1",
      "path": "/mnt/evo/thsxw/unitraj_av2_v1/repos/ScenarioNet/scenarionet/__init__.py",
      "sha256": "9592c51e3ec5da7c28e0739a8489aa5d3308e0259f226c892e7bbfd644319228"
    }
  },
  "process": {
    "argv_flags": [
      "-B"
    ],
    "env": {
      "CUDA_VISIBLE_DEVICES": "",
      "HF_HUB_OFFLINE": "1",
      "NVIDIA_VISIBLE_DEVICES": "",
      "PYTHONHASHSEED": "20261007",
      "PYTHONPATH": "/mnt/evo/thsxw/unitraj_av2_v1/repos/MetaDrive:/mnt/evo/thsxw/unitraj_av2_v1/repos/ScenarioNet",
      "TRANSFORMERS_OFFLINE": "1"
    }
  }
}
CPU_EOF
cat > "$R/native_probe.py" <<'CPU_EOF'
"""Run only source-bound imports and the synthetic cached-dataset CPU path."""
import importlib
import importlib.machinery
import importlib.metadata
import importlib.util
import json
import os
import pickle
import socket
import sys
import sysconfig
import traceback
from pathlib import Path


ROOT = Path(__file__).resolve().parent


def emit(name, **values):
    print(json.dumps({"stage": name, **values}, sort_keys=True, default=str), flush=True)


def require(condition, message):
    if not condition:
        raise ValueError(message)


def local_module(name):
    spec = importlib.util.spec_from_file_location(name, ROOT / (name + ".py"))
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def helpers():
    site_code = local_module("entry_site")
    site_code.os = os
    import hashlib
    site_code.hashlib = hashlib
    env_code = local_module("entry_environment")
    env_code.os = os
    route = local_module("entry_route")
    route.os, route.sys, route.importlib = os, sys, importlib
    route.entry_env, route.sha256_file = env_code, site_code.sha256_file
    route.entry_lr_adapter = local_module("entry_lr_adapter")
    samples = local_module("entry_samples")
    determinism = local_module("entry_determinism")
    fixture = local_module("fixture_recipe")
    fixture.hashlib, fixture.json, fixture.pickle, fixture.Path = hashlib, json, pickle, Path
    return site_code, route, samples, determinism, fixture


def require_local_write(path):
    if not isinstance(path, (str, bytes, os.PathLike)):
        return
    real = Path(os.fsdecode(path)).resolve()
    if real != Path("/dev/null") and real != ROOT and ROOT not in real.parents:
        raise PermissionError(f"CPU probe rejected external write: {real}")


def audit(event, args):
    if event == "open":
        path, mode, flags = args
        if flags & (os.O_WRONLY | os.O_RDWR | os.O_CREAT | os.O_TRUNC | os.O_APPEND):
            require_local_write(path)
    elif event in {"os.mkdir", "os.remove", "os.rmdir", "os.chmod", "os.chown", "os.truncate", "os.utime"}:
        require_local_write(args[0])
    elif event in {"os.rename", "os.link", "os.symlink"}:
        require_local_write(args[0])
        require_local_write(args[1])
    elif event == "socket.__new__" and args[1] != socket.AF_UNIX:
        raise PermissionError("CPU probe permits local AF_UNIX sockets only")
    elif event in {"socket.bind", "socket.connect"}:
        require_local_write(args[1])


def report_module(name, distribution, sha):
    try:
        module = importlib.import_module(name)
        path = getattr(module, "__file__", None)
        version = getattr(module, "__version__", None)
        metadata_version = None
        if distribution is not None:
            try:
                metadata_version = importlib.metadata.version(distribution)
            except importlib.metadata.PackageNotFoundError:
                pass
        emit("import", module=name, ok=True, path=path, real_path=os.path.realpath(path) if path else None,
             sha256=sha(path) if path else None, version=version, metadata_version=metadata_version,
             mapping=getattr(module, "MAPPING", None))
        return True
    except Exception as exc:
        emit("import", module=name, ok=False, error=repr(exc))
        traceback.print_exc()
        return False


def check_sources(values, route):
    bound_root = Path(values["unitraj_root"])
    require(bound_root == bound_root.resolve(strict=True), "canonical UniTraj root")
    files = {}
    for relative, expected in sorted(values["bound_source_sha256"].items()):
        path = bound_root / relative
        require(bound_root in path.resolve(strict=True).parents, f"external source: {relative}")
        actual = route.sha256_file(path)
        require(actual == expected, f"mismatched source: {relative}")
        files[relative] = actual
    route.check_route_sources(values)
    emit("bound_sources", root=bound_root, files=files)


def exercise_workers(rt, route, samples, determinism, fixture, spec):
    h5py = importlib.import_module("h5py")
    np, torch = rt.np, rt.torch
    require(not torch.cuda.is_initialized(), "unexpected initialized CUDA before dataset")
    out = ROOT / "fixtures"
    cache = out / "positive" / "probe" / "train"
    h5, keys = fixture.create_fixture(cache, h5py, np, spec)
    root, bindings = fixture.fixture_manifests(samples, out, h5, keys)
    frozen_path = Path(bindings["frozen_h_manifest"]["path"])
    roots_path = Path(bindings["frozen_root_record"]["path"])
    for binding in bindings.values():
        if binding:
            require(fixture.digest_file(binding["path"]) == binding["sha256"], "synthetic manifest integrity")
    members = samples.parse_manifest(frozen_path.read_bytes())
    frozen = json.loads(roots_path.read_bytes())["roots"]
    cfg = rt.OmegaConf.create({
        "method": {"model_name": "autobot"}, "train_data_path": ["synthetic/train/probe"],
        "cache_path": str(cache.parent.parent), "max_data_num": [spec["examples"]], "starting_frame": [0],
        "use_cache": True, "store_data_in_memory": False,
    })
    np.random.seed(spec["seed"])
    with determinism.ShuffleTrace(np) as trace:
        dataset = rt.build_dataset(cfg)
    fixture.equal("real cache shuffle trace", determinism.verify_shuffle_trace(trace.calls, [spec["examples"]]), [])
    fixture.equal("real dataset size", len(dataset), spec["examples"])
    emit("shuffle_trace", calls=trace.calls)
    old = (out / "in_memory_old_prefix").as_posix()
    for row in dataset.data_loaded.values():
        row["h5_path"] = old + "/0.h5"
    mapped = samples.map_h5_paths(dataset, [root], {"from_prefix": old, "to_prefix": cache.as_posix()})
    fixture.equal("positive POSIX mapping", [mapped["problems"], mapped["old_prefix_left"], mapped["mapped_per_root"]],
                  [[], 0, {"lab-synthetic-cache": spec["examples"]}])
    manifest = samples.build_manifest(dataset, [root])
    fixture.equal("real loader membership and read binding",
                  [samples.check_membership(manifest, members, [root]),
                   samples.check_read_binding(dataset, [root], frozen, fixture.digest_file)], [[], []])
    emit("synthetic_frozen", h5_sha256=fixture.digest_file(h5),
         file_list_sha256=fixture.digest_file(cache / "file_list.pkl"), bindings=bindings)
    options = {"devices": 1, "train_batch_size": spec["batch"], "load_num_workers": spec["workers"],
               "train_shuffle": spec["train_shuffle"], "drop_last": spec["drop_last"]}
    loader = route.build_loader(rt, options, samples.IdentityTrackingDataset(dataset), None,
                                torch.Generator(device="cpu").manual_seed(spec["seed"]))
    iterator = iter(loader)
    workers = iterator._workers
    coverage = []
    try:
        pids = [worker.pid for worker in workers if worker.is_alive()]
        fixture.equal("distinct live workers", len(set(pids)), 4)
        allocation = [iterator._task_info[idx][0] for idx in range(4)]
        fixture.equal("each live worker assigned one of the first four batches", allocation, list(range(4)))
        for number, batch in enumerate(iterator):
            indices = batch["cl89_sample_indices"]
            coverage.extend(indices)
            trajectories = batch["input_dict"]["obj_trajs"]
            fixture.equal("first batch size and placement", [batch["batch_size"], str(trajectories.device)],
                          [spec["batch"], "cpu"])
            expected = [int(dataset.data_loaded_keys[idx].rsplit("-", 1)[-1]) / 128 for idx in indices]
            require(trajectories[:, 0, 0, 0].tolist() == expected, "H5 content and returned identities")
            emit("batch", index=number, worker=allocation[number], count=len(indices), exact_h5_values=True,
                 start=indices[0], end=indices[-1])
        require(coverage == list(range(spec["examples"])), "ordered coverage")
    finally:
        iterator._shutdown_workers()
        dataset.close_files()
        dataset._get_file.cache_clear()
        emit("worker_exit", processes=[{"pid": w.pid, "alive": w.is_alive(), "exit_code": w.exitcode} for w in workers])
    require(all(not w.is_alive() and w.exitcode == 0 for w in workers), "worker exit")
    require(not torch.cuda.is_initialized(), "unexpected initialized CUDA after dataset")
    emit("four_worker_result", ok=True, cuda_initialized=False, rows=len(coverage), batches=len(coverage) // spec["batch"])


def main():
    require(os.getuid() == 1000090 and os.getenv("CUDA_VISIBLE_DEVICES") == "", "account and CUDA visibility")
    require(not sys.flags.no_site and not sys.flags.isolated and not sys.flags.ignore_environment
            and sys.dont_write_bytecode, "normal site and read-only bytecode")
    require(Path.cwd() == ROOT, "probe directory")
    sys.addaudithook(audit)
    status = (ROOT / "input.json").read_bytes()
    config = json.loads(status)
    values, spec = config["contract"], config["fixture"]
    require(config["authority"] is not None, "CPU draft awaiting decision")
    require(sys.orig_argv[1:-1] == config["process"]["argv_flags"], "startup flags")
    for name, value in config["process"]["env"].items():
        require(os.getenv(name) == value, f"process binding {name}")
    python_paths = config["process"]["env"]["PYTHONPATH"].split(os.pathsep)
    require(sys.path[1:3] == python_paths, "repository path order at Python startup")
    disk = os.statvfs(ROOT)
    emit("native_process", exe=sys.executable, version=sys.version, pid=os.getpid(), uid=os.getuid(),
         namespaces={ns: os.readlink("/proc/self/ns/" + ns) for ns in ("pid", "mnt", "net", "user")},
         cgroup=Path("/proc/self/cgroup").read_text().strip(),
         home_mount=[line for line in Path("/proc/self/mountinfo").read_text().splitlines() if line.split()[4] == "/home"],
         net_routes=Path("/proc/net/route").read_text().splitlines()[1:],
         available_bytes=disk.f_frsize * disk.f_bavail)
    site_code, route, samples, determinism, fixture = helpers()
    require(sysconfig.get_path("purelib") == values["site_pth_bindings"]["purelib"], "interpreter purelib")
    emit("site_precheck", **site_code.check_pth(values["site_pth_bindings"]))
    # A separate standard-library preflight checks these .pth bytes before this normal-site process starts.
    emit("normal_site_startup", paths=sys.path, flags=str(sys.flags),
         loaded_hooks=[name for name in sys.modules if name.startswith(("__editable__", "_cuda_bindings"))])
    check_sources(values, route)
    rt = route.load_runtime(values)
    route.check_bound_sources(values)
    emit("candidate_runtime", ok=True, route=rt.route_record)
    for name, distribution in (
        ("metadrive", "metadrive-simulator"), ("scenarionet", "scenarionet"),
    ):
        expected = config["package_identity"][name]
        module = sys.modules.get(name)
        raw = getattr(module, "__file__", None)
        observed = {"path": os.path.realpath(raw) if raw else None,
                    "sha256": site_code.sha256_file(raw) if raw else None,
                    "metadata_version": importlib.metadata.version(distribution)}
        emit("repository_identity", module=name, observed=observed, expected=expected, raw_path=raw)
        require(observed == expected and raw == expected["path"], f"actual import identity {name}")
    for name, dist in (
        ("metadrive.scenario.scenario_description", "metadrive-simulator"),
        ("scenarionet.common_utils", "scenarionet"), ("pytorch_lightning", "pytorch-lightning"),
        ("torch", "torch"), ("h5py", "h5py"),
    ):
        require(name in sys.modules, f"candidate did not load {name}")
        require(report_module(name, dist, site_code.sha256_file), f"recording imported module {name}")
    exercise_workers(rt, route, samples, determinism, fixture, spec)
    return 0


if __name__ == "__main__":
    sys.exit(main())
CPU_EOF
cat > "$R/site_precheck.py" <<'CPU_EOF'
"""Check frozen site and package identity without loading site or candidate packages."""
import hashlib
import json
import os
import socket
import sys
import sysconfig
from pathlib import Path


ROOT = Path(__file__).resolve().parent


def check(label, observed, expected):
    print(json.dumps({"precheck": label, "observed": observed, "expected": expected}, sort_keys=True), flush=True)
    if observed != expected:
        raise ValueError(label)


def main():
    check("isolated pre-site flags", [sys.flags.isolated, sys.flags.no_site, sys.flags.dont_write_bytecode], [1, 1, 1])
    check("process uid", os.getuid(), 1000090)
    config = json.loads((ROOT / "input.json").read_bytes())
    check("authority identity", config["authority"], {
        "path": "D:/Codex/2026-10-23/task-5/RULING_CL417_241_NATIVE_CPU_RETEST_r2.md",
        "sha256": "64d4532d8a24d78bcb2d04da3f5cbfa050ebf5375e3c878303c85b86a58c78c5",
    })
    check("approved process env", {name: os.environ.get(name) for name in config["process"]["env"]},
          config["process"]["env"])
    check("isolated network interfaces", [name for _, name in socket.if_nameindex()], ["lo"])
    bindings = config["contract"]["site_pth_bindings"]
    check("candidate purelib", sysconfig.get_path("purelib"), bindings["purelib"])
    scope = {"os": os, "hashlib": hashlib}
    excerpt = (ROOT / "entry_site.py").read_bytes()
    exec(compile(excerpt, str(ROOT / "entry_site.py"), "exec"), scope)
    record = scope["check_pth"](bindings)
    check("four site files", {name: row["sha256"] for name, row in record["files"].items()}, bindings["files"])
    for name, identity in config["package_identity"].items():
        path = Path(identity["path"])
        check(name + " canonical init file", str(path.resolve(strict=True)), str(path))
        check(name + " readable regular init file", path.is_file() and os.access(path, os.R_OK), True)
        check(name + " historical init SHA", scope["sha256_file"](path), identity["sha256"])


if __name__ == "__main__":
    main()
CPU_EOF
cat > "$R/SHA256SUMS" <<'CPU_EOF'
62a54dc1960694a686407b3afe1a95d06b3d95ddeaae0b56e3bd4389ddb0ca5e  entry_determinism.py
6356773e3f34e4bd84be17ffc8fdea79adb5940647be8f5d16a4fbc9c4cc594b  entry_environment.py
eff4a9e86df9388795025dac05560312797f2cf0de7dfcf99b7d625f79c61ba0  entry_lr_adapter.py
146a0890b57d5c2326dc9fa59e48113586fef0e25d6e7c275c02c1ff7d15dadd  entry_route.py
3b6f8a8be796f92ccdb57363304297701caf8f6413ec1d8394a13daf80a788cd  entry_samples.py
d8f3c3dfcb7d9eab68f1033361206237bf360599f1c416c6ce3c0422162cfa4f  entry_site.py
96f65b95dab7d6b11cb8135374945ebcfd50a31a939396eedd7a9f0365cf68f4  fixture_recipe.py
266b3d00bec33c39d01be34d3dcb1fb458fd3507d8af3e875bccb9d614b6d9c1  input.json
3d5017eb2f5ddce77c9b992f7a6bed40b47993729cf9d39b005b4aa66fa4f676  native_probe.py
2a9547af690a000ae93c8ea2823fa5dc117a5056fce6b96b8135fea5f64e03e9  site_precheck.py
CPU_EOF
# Shell-only identity context for a possible read-only disposition check.
cd "$R"
sha256sum SHA256SUMS
sha256sum -c SHA256SUMS
date -Is
df -B1 --output=source,avail,target -- "$R"
findmnt -n -T "$R" -o FSTYPE,TARGET
for ns in pid mnt net user; do printf 'HOST_NS %s ' "$ns"; readlink "/proc/self/ns/$ns"; done
printf 'HOST_CGROUP '; cat /proc/self/cgroup
cat > "$R/cpu_supervisor.txt" <<CPU_SUPERVISOR
host=newslab-server-241
uid=$(id -u)
shell_pid=$$
shell_start_ticks=$(awk '{print $22}' "/proc/$$/stat")
boot_id=$(cat /proc/sys/kernel/random/boot_id)
workspace=$R
CPU_SUPERVISOR
cat "$R/cpu_supervisor.txt"
set +e
env -i PATH=/usr/bin:/bin HOME="$R/home" TMPDIR="$R/tmp" XDG_CACHE_HOME="$R/cache" \
  XDG_CONFIG_HOME="$R/config" MPLCONFIGDIR="$R/cache/matplotlib" TORCH_HOME="$R/cache/torch" \
  HF_HOME="$R/cache/huggingface" TRITON_CACHE_DIR="$R/cache/triton" CUDA_CACHE_PATH="$R/cache/cuda" \
  CUDA_VISIBLE_DEVICES='' HF_HUB_OFFLINE=1 NVIDIA_VISIBLE_DEVICES='' PYTHONHASHSEED=20261007 PYTHONPATH=/mnt/evo/thsxw/unitraj_av2_v1/repos/MetaDrive:/mnt/evo/thsxw/unitraj_av2_v1/repos/ScenarioNet TRANSFORMERS_OFFLINE=1 \
  OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 LANG=C.UTF-8 PYTHONUNBUFFERED=1 \
  /usr/bin/unshare --user --map-current-user --mount --net --pid --fork --mount-proc \
  /usr/bin/timeout 110s /bin/sh -c '
    "$1" -I -B -S "$2/site_precheck.py" || exit "$?"
    printf "CPU_PHASE regular_site\n"
    exec "$1" -B "$2/native_probe.py"
  ' cpu-retest "$P" "$R"
status=$?
printf 'NATIVE_SUBPROCESS_RC %s\n' "$status"
printf '%s\n' "$status" > "$R/cpu_exit_status.txt"
sha256sum -c SHA256SUMS
date -Is
exit "$status"
