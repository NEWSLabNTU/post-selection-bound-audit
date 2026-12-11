"""CL v0.88.1 section 3.2: SERIAL_CONFIG_C2R_v4_1_B.json from b8515647 (read only): the v0.88 R1b changes -- produced
by the build() of cl88_c2r_tools/config/build_c2r_config.py itself, read and exec'd unchanged -- plus the rebind of the
dev-v1 exception to the new record and third source, and the c2r registrations.  The blocked draft 71ad3517 stays as it
is; this is a separate file.  Serialisation as b8515647 (indent=1, sort_keys, ensure_ascii=False, no final newline).
Run: python -B build_config_b.py   (writes the config exclusively next to this file; refuses if it exists)"""
import hashlib
import json
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
TOOLS = HERE.parent
T5 = TOOLS.parent
V88_BUILD = T5 / 'cl88_c2r_tools' / 'config' / 'build_c2r_config.py'
V88_BUILD_SHA = '310fdc5d810ccbc77066e82fcfe0b43159b8c6a69fc56dfd9625c226e06c89a5'
BASE = T5 / 'cl83_driver_v4_1' / 'config' / 'SERIAL_CONFIG_C2_v4_1_DRAFT.json'
OUT = HERE / 'SERIAL_CONFIG_C2R_v4_1_B.json'
RUNTIME = '/mnt/disk1/thsxw/unitraj_av2_v1/runtime/task_CL75_h5_serial/'
RECORD = TOOLS / 'record' / 'RESUME_EXCEPTION_RULING_dev-v1_c2r.json'
RECORD_SHA = '8280ade7a5c42681e9fdfd2d25c9006d0f72b4095d6ca00929a7b8d4182e4224'
NOTE_NAME, NOTE_SHA = 'APPROVAL_NOTE_CL_v0_88_1.md', '96b4d6fafd1a60431232f62065cb1900c60b499b7df046be25dc0a26d1b5d38a'
OLD_RECORD = ('RESUME_EXCEPTION_RULING_dev-v1.json', '790968edfb041654115b2aabc2b6454abe0a433ecac21092aa5b7db2ced12d87')
RULING_ITEMS = [  # name + SHA only (no 'path' key: not a file binding, not looked up on the server by this registration)
    {'name': 'PROMPT_CL_v0_88_c2_recovery_local.md', 'sha256': '4b5b00ed33873153a54c14dd710be8f23609f3b1259c2a78928b36ca6d5d9aa4', 'local_dir': 'cl88_c2r_tools'},
    {'name': 'RULING_2026-10-30_1451_recovery_scope.md', 'sha256': 'af50be48017feba2e86bcf38c3d9f75a2ef2114a3d5c865d19f334df5e540666', 'local_dir': 'cl88_c2r_tools'},
    {'name': 'APPROVAL_NOTE_CL_v0_88.md', 'sha256': '787106a18777f29c20713c0fbe726bda45b3d1c8479cb7f6c5f2c4cbec47b621', 'local_dir': 'cl88_c2r_tools'},
    {'name': 'PROMPT_CL_v0_88_1_c2_recovery_local.md', 'sha256': 'e2c1d50ca51d54cee0c33802b2c100a1fd883451d0903041ed828e72a5c5890a', 'local_dir': 'cl88_1_c2r_tools'},
    {'name': 'RULING_2026-10-30_1519_dev_exception_rebind.md', 'sha256': 'e32b7f16e3bf5bd79170e9076ae9820b694db72f5b83b7fc4400ba5022697ee3', 'local_dir': 'cl88_1_c2r_tools'},
    {'name': NOTE_NAME, 'sha256': NOTE_SHA, 'local_dir': 'cl88_1_c2r_tools'},
]
RULING_USE = ('all six are read and checked locally by name and full SHA (the runner, before any SSH). '
              'APPROVAL_NOTE_CL_v0_88_1.md is in addition deployed as the third resume.stopped_pending_ruling[0].ruling_sources '
              'item and read by the driver there; that remote binding is the ruling_sources item, not this registration. '
              'The other five are not deployed because of this registration and are not looked up on the server.')
REVISION = ('CL v0.88.1 C-2R config (option B) derived from SERIAL_CONFIG_C2_v4_1_DRAFT.json b8515647266b414ea9187e349760f9d7c1661baf90eb123cac81ebe6e58c451f: '
            'the v0.88 R1b changes (batch 0003 under task_id cl88-train-s02-batch-0003-autobot-full-r2 and output_root '
            '.../train-s02-batch-0003-autobot-full-r2; resume.start 0003; execution_list 0003 -> 0004 -> 0005 -> 0001; '
            'batch 0002 in resume.prior_committed), plus the dev-v1 exception rebound to RESUME_EXCEPTION_RULING_dev-v1_c2r.json '
            'and three ruling_sources (ruling 15:19, approval note 15:27), plus the c2r registrations (not read by the driver); '
            'every other key as in the base')


def sha(b):
    return hashlib.sha256(b).hexdigest()


def v88_build():
    raw = V88_BUILD.read_bytes()
    if sha(raw) != V88_BUILD_SHA:
        raise SystemExit('v0.88 build script SHA mismatch')
    ns = {'__name__': 'build_c2r_config_v0_88', '__file__': str(V88_BUILD)}
    exec(compile(raw.decode('utf-8'), str(V88_BUILD), 'exec'), ns)
    return ns


def build():
    if sha(RECORD.read_bytes()) != RECORD_SHA:
        raise SystemExit('new record SHA mismatch')
    ns = v88_build()
    base, cfg = ns['build'](BASE.read_bytes())
    s = cfg['resume']['stopped_pending_ruling'][0]
    s['ruling_record'] = {'path': RUNTIME + RECORD.name, 'sha256': RECORD_SHA}
    s['ruling_sources'] = list(s['ruling_sources']) + [{'path': RUNTIME + NOTE_NAME, 'sha256': NOTE_SHA}]
    cfg['c2r']['ruling'] = {'items': RULING_ITEMS, 'use': RULING_USE}
    cfg['c2r']['dev_exception_rebind'] = {
        'old_record': {'name': OLD_RECORD[0], 'sha256': OLD_RECORD[1]},
        'new_record': {'name': RECORD.name, 'sha256': RECORD_SHA},
        'scope': ('the new record replaces the old one for this C-2R config only; the old record stays the authorization '
                  'record of the old config b8515647... and the old run run-1793324090858532204, its historical effect not revoked'),
        'acceptance_status': 'dev-v1 stays NOT_ACCEPTED, isolated and kept, residual billed'}
    cfg['c2r']['blocked_draft'] = {
        'config': {'name': 'SERIAL_CONFIG_C2R_v4_1_DRAFT.json', 'sha256': '71ad35172bf79a0ec8cc0ed5c3a8237fff205a0691682a395ba4c0618d43fd0c'},
        'report': {'name': 'REPORT.md', 'sha256': '39ab0053341046abb60eb222e3f37e96efd81a2e1500dc0ac87eb0563ba49792'},
        'meaning': 'the v0.88 stop at P2, kept as is; not a deployment candidate'}
    cfg['revision'] = REVISION
    return base, cfg, ns['dump']


def main():
    _, cfg, dump = build()
    data = dump(cfg)
    with open(OUT, 'xb') as handle:
        handle.write(data)
    print(json.dumps({'out': str(OUT), 'bytes': len(data), 'sha256': sha(data)}))


if __name__ == '__main__':
    sys.exit(main())
