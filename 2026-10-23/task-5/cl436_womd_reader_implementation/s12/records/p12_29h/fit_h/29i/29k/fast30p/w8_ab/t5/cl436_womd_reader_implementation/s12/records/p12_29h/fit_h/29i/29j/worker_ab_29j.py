"""Fixed AutoBot P12 rehearsal entry. A released digest enters from custody."""

import csv
import hashlib
import importlib
import importlib.util
import io
import json
import os
import re
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
TT = HERE.parents[6]
SITE = Path('/home/thsxw/cl436_womd_reader/p12_29j')
OWNER = HERE.parent / 'next/autobot_c436_owner_r2.py'
OWNER_SHA = '43e2eb4afc2fd8f01a77ea4f73e13988c70eb06c22319c3d6c3ae085f8374248'
APP = Path('/home/thsxw/cl436_womd_reader/formal_dev35_evo20/bindings')
FROZEN = TT / 'cl436_womd_reader_implementation/s12/records/cl885_candidate_and_A/candidate/dev35/cl298'
PYTHON = Path('/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python')
RELEASE_ENV = 'CL436_AB_29J_RELEASE_SHA256'
PURPOSE = 'P12 AutoBot label-free full-cell rehearsal'
FLAG = ('--p12-meter-worker', 'AutoBot')
WORLDS = ('AB', 'none', 'A', 'B')
MUTATIONS = {
    'os.chmod', 'os.chown', 'os.link', 'os.remove', 'os.rename',
    'os.rmdir', 'os.symlink', 'os.truncate', 'os.utime',
}
WRITE_FLAGS = os.O_WRONLY | os.O_RDWR | os.O_APPEND | os.O_CREAT | os.O_TRUNC
CREATE_EXCLUSIVE = os.O_CREAT | os.O_EXCL


def need(condition, code):
    if not condition:
        raise ValueError(code)


def is_sha(value):
    return type(value) is str and re.fullmatch(r'[0-9a-f]{64}', value) is not None


def sha(raw):
    return hashlib.sha256(raw).hexdigest()


def fixed(path):
    need(path.is_absolute() and path.resolve(strict=True) == path and path.is_file(), 'fixed-file')
    return path.read_bytes()


def bound(path, expected):
    need(is_sha(expected), 'expected-digest')
    raw = fixed(path)
    need(sha(raw) == expected, 'file-digest')
    return raw


def unique_fields(pairs):
    obj = dict(pairs)
    need(len(obj) == len(pairs), 'duplicate-release-field')
    return obj


def read_release(raw, expected):
    need(is_sha(expected) and sha(raw) == expected, 'external-release-digest')
    doc = json.loads(raw, object_pairs_hook=unique_fields)
    pins = ('worker_sha256', 'stage_manifest_sha256', 'grant_sha256', 'f0_view_sha256')
    need(type(doc) is dict and set(doc) == {'purpose', 'site', 'attempt', *pins}
         and (doc['purpose'], doc['site']) == (PURPOSE, '241')
         and all(is_sha(doc[key]) for key in pins), 'release-scope')
    attempt = doc['attempt']
    need(type(attempt) is str and re.fullmatch(r'[a-zA-Z0-9][a-zA-Z0-9_-]{0,63}', attempt), 'release-attempt')
    return doc


def check_stage(raw, stage):
    table = csv.DictReader(io.StringIO(raw.decode('utf-8')), delimiter='\t')
    need(table.fieldnames == ['path', 'sha256'], 'stage-schema')
    seen = set()
    for row in table:
        name = row['path']
        needs = Path(name)
        need('/' in name and not needs.is_absolute() and not needs.drive and '\\' not in name
             and name == needs.as_posix() and '..' not in needs.parts and name not in seen, 'stage-path')
        seen.add(name)
        bound(stage / needs, row['sha256'])
    need(seen, 'stage-empty')
    return seen


def verified_release():
    need(TT == SITE / 't5' and Path(__file__).resolve() == HERE / 'worker_ab_29j.py', 'entry-layout')
    need(Path(sys.executable).resolve() == PYTHON.resolve(strict=True), 'interpreter-origin')
    expected = os.environ.get(RELEASE_ENV)
    need(is_sha(expected), 'release-pin-required')
    doc = read_release(fixed(SITE / 'admission/AB_29J_RELEASE.json'), expected)
    script = HERE / 'worker_ab_29j.py'
    bound(script, doc['worker_sha256'])
    members = check_stage(bound(SITE / 'admission/AB_29J_STAGE.tsv', doc['stage_manifest_sha256']), TT)
    need({script.relative_to(TT).as_posix(), OWNER.relative_to(TT).as_posix()} <= members, 'stage-coverage')
    return doc


def bind_owner():
    bound(OWNER, OWNER_SHA)
    sys.path.insert(0, str(OWNER.parent))
    spec = importlib.util.find_spec(OWNER.stem)
    need(spec is not None and Path(spec.origin).resolve() == OWNER, 'owner-origin')
    return importlib.import_module(OWNER.stem)


class DomainResult:
    """Process-local custody. Hold one complete object without inspecting its values."""

    def __init__(self):
        self.value = None

    def retain(self, value):
        need(self.value is None and type(value) is dict and tuple(value) == WORLDS, 'custody-result')
        self.value = value


def audit_attempt(attempt):
    directory = os.fspath(attempt)
    marks = {os.fspath(attempt / name) for name in ('START.json', 'OWNER_RETURN.json')}

    def check(event, args):
        if event == 'open':
            path, _, flags = args
            if flags is not None and flags & WRITE_FLAGS:
                if path not in marks or flags & CREATE_EXCLUSIVE != CREATE_EXCLUSIVE:
                    raise PermissionError('p12-write-outside-attempt')
        elif event == 'os.mkdir':
            path, _, dir_fd = args
            if path != directory or dir_fd not in (-1, None):
                raise PermissionError('p12-mkdir-outside-attempt')
        elif event in MUTATIONS:
            raise PermissionError('p12-mutation-outside-attempt')

    return check


def custody(owner_module, release):
    attempt = SITE / 'attempts' / release['attempt']
    retained = DomainResult()

    def owner(run):
        grant = bound(SITE / 'admission/AB_29J_GRANT.json', release['grant_sha256'])
        view = bound(SITE / 'admission/AB_29J_F0_VIEW.json', release['f0_view_sha256'])
        receive = owner_module.make_owner(
            attempt, fixed(APP / 'config.json'), fixed(APP / 'CODE_MANIFEST.json'),
            grant, release['grant_sha256'], view, release['f0_view_sha256'], FROZEN, retained.retain,
        )
        # C4513 has already opened its administrative stream when it calls this owner.
        sys.addaudithook(audit_attempt(attempt))
        receive(run)

    return owner


def main():
    args = tuple(sys.argv[1:])
    if args not in (('--supervise',), FLAG):
        return 1
    try:
        release = verified_release()
        owner_module = bind_owner()
        supervisor = owner_module.bind_supervisor()
    except (OSError, ValueError, ImportError, RuntimeError):
        if args == ('--supervise',):
            print(json.dumps(dict(terminal='incomplete', worker_exit=None, stages={},
                                  sample_misses=None, unmeasured=[], failed_stages=[])))
        return 1

    if args == FLAG:
        return supervisor.worker('AutoBot', custody(owner_module, release))

    report = supervisor.supervise('AutoBot', str(HERE / 'worker_ab_29j.py'))
    print(json.dumps(report, sort_keys=True, allow_nan=False, separators=(',', ':')))
    return 0 if report['terminal'] == 'ok' else 1


if __name__ == '__main__':
    raise SystemExit(main())
