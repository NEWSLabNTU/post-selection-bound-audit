"""AutoBot 29K parallel profiling candidate. The original worker owns the meter."""

import hashlib
import importlib
import importlib.util
import json
import os
import re
import sys
from collections import Counter
from pathlib import Path, PurePosixPath
from types import SimpleNamespace

HERE = Path(__file__).resolve().parent
SITE = Path('/home/thsxw/cl436_womd_reader/p12_29j')
STAGE = SITE / 't5'
PROFILE_REL = PurePosixPath('cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/fast30p')
BOUND_SHA = '4b6a35de5948c7ac9323f05a3e93cc390c7331ce993b5fc394d1dee2a71043f2'
WORKER = 'worker_ab_29k.py'
SOURCE = 'source_ab_29k.py'
LAUNCHER = 'launch_ab_29k.sh'
BASE_REL = 'cl436_womd_reader_implementation/s12/records/p12_29h/fit_h/29i/29j/worker_ab_29j.py'
BASE_SHA = '92250e76597923fbf8649d81b53c5066b4c2315b2d21dae6d1fef65bf0a84ff3'
STAGE_SHA = '3b2d530a3a4b5de812673d130f4851c4314c541a7681bf33423e7c2ccc84d776'
CONFIG_SHA = '1eca6e2d8678da943eb76a801c85d4291fc2e419567f540f05cb1fb78b8bc8e1'
MANIFEST_SHA = 'c5b0a5cacfd94e18d1373f7d57d777783b05312c3140e1c4f0c87b9f39d25987'
ATTEMPT = 'AB29KFAST01'
ADMIN_NAME = 'CL436_INPUT_ADMIN.json'
PURPOSE = 'P12 AutoBot label-free full-cell rehearsal'
ENV = 'CL436_AB_29K_RELEASE_SHA256'
FLAG = ('--p12-meter-worker', 'AutoBot')
SAFE_CODES = {
    'issued-config', 'issued-code-manifest', 'issued-feature-inputs', 'issued-s0-runtime',
    'issued-cache-count', 'issued-member-digest', 'cache-roster-fields', 'independent-fold-axis',
    'independent-history-axis', 'issued-header', 'ledger-roster-fields', 'original-ledger-axis',
    'ledger-menu-size', 'index-shard-identity', 'duplicate-index-shard', 'shared-physical-path',
    'second-physical-open', 'issued-shard-digest', 'shard-columns', 'final-original-support',
    'read-ab-already-consumed', 'custody-result', 'member_changed_during_read', 'member_not_regular',
    's0_full_digest', 's0_full_order', 's0_full_coverage', 's0_native_layout', 'member_digest',
    'shard_name', 'cache_identity', 'fold_cache_index', 'physical', 'fit-order',
    'axis-pins', 'anchor', 'anchor-order', 'no-replacement',
}


def need(condition, code):
    if not condition:
        raise ValueError(code)


def is_sha(value):
    return type(value) is str and re.fullmatch(r'[0-9a-f]{64}', value) is not None


def sha(raw):
    return hashlib.sha256(raw).hexdigest()


def fixed(path, expected):
    need(is_sha(expected) and path.resolve(strict=True) == path and path.is_file(), 'release-file')
    raw = path.read_bytes()
    need(sha(raw) == expected, 'release-digest')
    return raw


def unique(pairs):
    fields = dict(pairs)
    need(len(fields) == len(pairs), 'release-duplicate')
    return fields


def release_record(raw, expected):
    need(is_sha(expected) and sha(raw) == expected, 'external-release-digest')
    doc = json.loads(raw, object_pairs_hook=unique)
    pins = {'worker_sha256', 'source_sha256', 'launcher_sha256', 'stage_manifest_sha256',
            'config_sha256', 'code_manifest_sha256'}
    need(type(doc) is dict and set(doc) == {'purpose', 'cell', 'site', 'attempt', *pins,
                                          'paired_files', 'paired_workers'}
         and tuple(doc[k] for k in ('purpose', 'cell', 'site', 'attempt'))
         == (PURPOSE, 'AutoBot', '241', ATTEMPT)
         and all(is_sha(doc[k]) for k in pins)
         and (doc['stage_manifest_sha256'], doc['config_sha256'], doc['code_manifest_sha256'])
         == (STAGE_SHA, CONFIG_SHA, MANIFEST_SHA), 'release-scope')
    files = doc['paired_files']
    workers = doc['paired_workers']
    need(type(files) is list and type(workers) is int and workers > 0, 'paired-release')
    paths = set()
    for row in files:
        need(type(row) is list and len(row) == 2 and type(row[0]) is str and is_sha(row[1]),
             'paired-release')
        rel = PurePosixPath(row[0])
        need(rel.parts and rel.parts[0] == 'cl1329_keyan11' and rel.as_posix() == row[0]
             and '..' not in rel.parts and '\\' not in row[0] and rel.suffix == '.py'
             and rel not in paths, 'paired-release')
        paths.add(rel)
    need({PROFILE_REL / 'paired_h.py', PROFILE_REL / 'parts_30p.py'} <= paths, 'paired-release')
    return doc


def import_bound(path, want):
    fixed(path, want)
    sys.path.insert(0, str(path.parent))
    spec = importlib.util.find_spec(path.stem)
    need(spec is not None and Path(spec.origin).resolve() == path, 'overlay-import')
    return importlib.import_module(path.stem)


def bootstrap():
    need(HERE == SITE / '29k/fast30p', 'overlay-location')
    expected = os.environ.get(ENV)
    release = release_record(fixed(HERE / 'AB_29K_RELEASE.json', expected), expected)
    fixed(HERE / WORKER, release['worker_sha256'])
    fixed(HERE / SOURCE, release['source_sha256'])
    fixed(HERE / LAUNCHER, release['launcher_sha256'])
    base = import_bound(STAGE / BASE_REL, BASE_SHA)
    need(Path(sys.executable).resolve() == base.PYTHON.resolve(strict=True), 'interpreter')
    base.check_stage(fixed(SITE / 'admission/AB_29J_STAGE.tsv', STAGE_SHA), STAGE)
    owner_module = base.bind_owner()
    return base, owner_module, owner_module.bind_supervisor(), release


def bind_profile(control, release):
    profile_path = STAGE / PROFILE_REL / 'paired_h.py'
    paths = [profile_path.parent]
    for name, pin in release['paired_files']:
        path = STAGE / name
        fixed(path, pin)
        if path != profile_path and path.stem in sys.modules:
            need(Path(sys.modules[path.stem].__file__).resolve() == path, 'paired-origin')
        paths.append(path.parent)
    sys.path[:0] = list(dict.fromkeys(map(str, paths)))
    # parts_30p imports this name in both the owner and its prestarted workers.
    import_bound(HERE / 'bound30p.py', BOUND_SHA)
    # Both versions are named paired_h.py; keep the already-bound original module.
    spec = importlib.util.spec_from_file_location('p12_ab_paired_30p', profile_path)
    profile = importlib.util.module_from_spec(spec)
    sys.modules[spec.name] = profile
    spec.loader.exec_module(profile)
    need(callable(profile.paired) and callable(profile.prestart), 'paired-entry')
    link = control.meter.link
    # Keep the original module available to the shared implementation itself.
    # The measured job retains the original schedule and fixed-band functions.
    link.paired_h = SimpleNamespace(**(vars(link.paired_h) | {'paired': profile.paired}))
    return profile.prestart(workers=release['paired_workers'])


def reason(exc):
    if isinstance(exc, OSError):
        return 'input-or-output-io'
    value = str(exc) if isinstance(exc, ValueError) else ''
    return value if value in SAFE_CODES else 'engine-or-input-error'


def install_audit(base, attempt, admin_file):
    original = base.audit_attempt(attempt)

    def audit(event, args):
        if event == 'open':
            path, _, flags = args
            if (path == os.fspath(admin_file) and flags is not None
                    and flags & base.CREATE_EXCLUSIVE == base.CREATE_EXCLUSIVE):
                return
        original(event, args)

    sys.addaudithook(audit)


def custody(base, owner_module, control, release):
    attempt = SITE / 'attempts' / ATTEMPT
    admin_file = SITE / f'admin_{ATTEMPT}' / ADMIN_NAME
    retained = base.DomainResult()

    def owner(run):
        need(attempt.parent.resolve(strict=True) == attempt.parent
             and admin_file.parent.resolve(strict=True) == admin_file.parent
             and not admin_file.exists() and not admin_file.is_symlink(), 'attempt-layout')
        install_audit(base, attempt, admin_file)
        attempt.mkdir(mode=0o700)
        owner_module.write_mark(attempt, 'START.json', 'reading-not-yet-entered')
        counts = Counter()
        stage = 'source-bind'
        code = 'interrupted'
        disposition = 'failed'

        def trace(seed, role, status):
            counts[(seed if seed is not None else 'shared', role, status)] += 1

        try:
            profile_workers = bind_profile(control, release)
            sys.path.insert(0, str(owner_module.HERE.parent.parent.parent))
            sys.path.insert(0, str(owner_module.HERE))
            source = import_bound(HERE / SOURCE, release['source_sha256'])
            config = fixed(base.APP / 'config.json', CONFIG_SHA)
            manifest = fixed(base.APP / 'CODE_MANIFEST.json', MANIFEST_SHA)
            original = source.bind(config, manifest, base.FROZEN, owner_module.BoundView, trace)

            def read_ab():
                nonlocal stage
                stage = 'label-free-read'
                ready = original()
                stage = 'common-cpu'
                return ready

            with profile_workers:
                retained.retain(run(read_ab))
            stage, code, disposition = 'owner-return', 'ok', 'retained-awaiting-worker-exit'
        except Exception as exc:
            code = reason(exc)
            raise
        finally:
            owner_module.write_mark(attempt, 'OWNER_RETURN.json', disposition)
            rows = [{'seed': seed, 'role': role, 'status': state, 'count': count}
                    for (seed, role, state), count in sorted(counts.items(), key=lambda i: str(i[0]))]
            with admin_file.open('x', encoding='utf-8', newline='\n') as out:
                json.dump({'cell': 'AutoBot', 'stage': stage, 'code': code, 'open_roles': rows},
                          out, separators=(',', ':'), sort_keys=True)
                out.write('\n')
                out.flush()
                os.fsync(out.fileno())

    return owner


def main():
    args = tuple(sys.argv[1:])
    if args not in (('--supervise',), FLAG):
        return 1
    try:
        base, owner_module, control, release = bootstrap()
    except (OSError, ValueError, ImportError, RuntimeError):
        if args == ('--supervise',):
            print(json.dumps(dict(terminal='incomplete', worker_exit=None, stages={},
                                  sample_misses=None, unmeasured=[], failed_stages=[])))
        return 1
    if args == FLAG:
        return control.worker('AutoBot', custody(base, owner_module, control, release))
    report = control.supervise('AutoBot', str(HERE / WORKER))
    print(json.dumps(report, sort_keys=True, allow_nan=False, separators=(',', ':')))
    return 0 if report['terminal'] == 'ok' else 1


if __name__ == '__main__':
    raise SystemExit(main())
