"""Check only a locally composed request, with no SSH or real path resolution."""
import hashlib
import json
import runpy
import stat
from pathlib import Path, PurePosixPath
from tempfile import TemporaryDirectory
from types import SimpleNamespace

BASE = Path(__file__).resolve().parent
RECORDS = BASE.parents[3]
ISSUED = RECORDS / 'cl436_formal_presign' / 'issued_20261206'
DEV35 = RECORDS / 'cl885_candidate_and_A' / 'candidate' / 'dev35'


def approved_admin(name, want):
    raw = (ISSUED / name).read_bytes()
    check('issued_' + name, hashlib.sha256(raw).hexdigest(), want)
    return json.loads(raw)


def formal_position(cfg):
    slots = {
        'cache_index': str(PurePosixPath(cfg['cache']['dir']) / 'WINDOWS.jsonl'),
        'original_folds': cfg['folds'][0], 'history_features': cfg['history'][0],
    }
    for seed in ('20261006', '20261007', '20261008'):
        tag = seed[-2:]
        ledger = PurePosixPath(cfg['ledgers'][seed]['dir'])
        slots.update({f's0_{tag}': cfg['s0_features'][seed][0],
                      f'header_{tag}': str(ledger / 'HEADER.json'),
                      f'index_{tag}': str(ledger / 'INDEX.json')})
    return slots


def main():
    shell = (BASE / 'ab_p12_prereq_29i.sh').read_bytes()
    prefix = b"#!/bin/sh\nexec /mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python -I -B - <<'P12_AB_PREREQ_PY'\n"
    suffix = b'\nP12_AB_PREREQ_PY\n'
    check('exact_sh_envelope', shell.startswith(prefix) and shell.endswith(suffix) and b'\r' not in shell, True)
    with TemporaryDirectory() as temp:
        program = Path(temp) / 'probe.py'
        program.write_bytes(shell[len(prefix):-len(suffix)] + b'\n')
        api = runpy.run_path(str(program))
    packet, file_state = api['packet'], api['file_state']
    operative_software = {
        api['PACKAGE'] + '/' + rel: expected for rel, expected in api['SOFTWARE'].values()
    }
    names = {
        'cache_index', 'original_folds', 'history_features',
        *('s0_' + s for s in ('06', '07', '08')),
        *(prefix + s for s in ('06', '07', '08') for prefix in ('header_', 'index_')),
    }
    check('metadata_roles', set(api['METADATA']), names)
    check('software_count', len(operative_software), 5)
    cfg = approved_admin('config.json', '1eca6e2d8678da943eb76a801c85d4291fc2e419567f540f05cb1fb78b8bc8e1')
    manifest = approved_admin('CODE_MANIFEST.json', 'c5b0a5cacfd94e18d1373f7d57d777783b05312c3140e1c4f0c87b9f39d25987')
    check('exact_issued_position_match', all(api['METADATA'][role] == path
                                              for role, path in formal_position(cfg).items()), True)
    for role, (rel, expected) in api['SOFTWARE'].items():
        check('software_pin_' + role,
              hashlib.sha256((DEV35 / rel).read_bytes()).hexdigest() == expected == manifest['files'][rel], True)
    opened = []

    def digest(path):
        opened.append(path)
        return operative_software[path]

    ok = packet(lambda _: 'REGULAR', digest)
    check('code_when_all_expected', ok['code'], 0)
    check('all_software_opened_only', set(opened), set(operative_software))
    check('research_opens', len(opened) - len(operative_software), 0)
    check('research_flags', tuple(ok[field] for field in ('data_opened', 'input_digests_checked', 'read_authorized')),
          (False, False, False))
    third = api['METADATA']['s0_08']
    absent = packet(lambda p: 'MISSING' if p == third else 'REGULAR', digest)
    check('single_missing_08', (absent['code'], delta(ok, absent, 'metadata')), (1, {'s0_08': 'MISSING'}))
    reader = api['PACKAGE'] + '/' + api['SOFTWARE']['reader'][0]
    bad = packet(lambda _: 'REGULAR', lambda p: '0' * 64 if p == reader else operative_software[p])
    check('single_bad_software', (bad['code'], delta(ok, bad, 'software')), (1, {'reader': 'MISMATCH'}))

    def mock_lstat(path):
        return SimpleNamespace(st_mode=stat.S_IFREG if path == '/fixture/member' else stat.S_IFDIR)

    check('metadata_regular', file_state('/fixture/member', mock_lstat), 'REGULAR')
    check('metadata_symlink_component', file_state(
        '/fixture/member', lambda p: SimpleNamespace(st_mode=stat.S_IFLNK) if p == '/fixture' else mock_lstat(p)),
          'SYMLINK')


def delta(base, changed, key):
    return {k: v for k, v in changed[key].items() if base[key][k] != v}


def check(role, observed, expected):
    def shown(value):
        return sorted(value) if isinstance(value, set) else value

    if role == 'all_software_opened_only':
        print(f'{role}: observed={observed == expected!r} expected=True', flush=True)
    else:
        print(f'{role}: observed={shown(observed)!r} expected={shown(expected)!r}', flush=True)
    if observed != expected:
        raise ValueError(role)


if __name__ == '__main__':
    main()
