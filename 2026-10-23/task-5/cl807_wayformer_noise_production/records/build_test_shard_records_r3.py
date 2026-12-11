"""Build test_cl807_shard_records_r3.py from r2 (083914110680...) by exact, counted replacements (user approved r3, 2026-12-06)."""
from hashlib import sha256
from pathlib import Path

HERE = Path(__file__).resolve().parent
SOURCE = HERE / 'test_cl807_shard_records_r2.py'
TARGET = HERE / 'test_cl807_shard_records_r3.py'
SOURCE_SHA = '083914110680eeb045cf0fb7977b2e874418ae98c2631518dd4a6e931b078a05'

raw = SOURCE.read_bytes()
if sha256(raw).hexdigest() != SOURCE_SHA:
    raise SystemExit('r2 digest differs')
text = raw.decode('utf-8')

EDITS = [
    ('"""r2, supersedes test_cl807_shard_records.py (run once 2026-12-06): its S1_unregistered_window case passed\n'
     'wid twice to record_for (a TypeError in this harness, not in the module); r2 takes the ordinal default from ORDINALS.get\n'
     'and passes the unregistered window id positionally. No case is dropped or changed otherwise.\n',
     '"""r3, supersedes test_cl807_shard_records_r2.py (run once 2026-12-06; the user approved r3 at about 20:00).\n'
     "r2's S2_position_differs case passed position twice to record_for, the same harness mechanism as run 1 (wid).\n"
     'r3 changes a recorded position or window id only through keyword-only as_position / as_wid, refuses unknown\n'
     'override names, and adds --t5 for the layout on 142. No case is dropped; no expected value changed.\n'
     'r2 itself superseded test_cl807_shard_records.py (wid passed twice).\n'),
    ('usage: python test_cl807_shard_records.py WORK_PARENT [--windows-dir-fsync-stand-in]\n',
     'usage: python test_cl807_shard_records_r3.py WORK_PARENT [--t5 DIR] [--windows-dir-fsync-stand-in]\n'
     '  --t5 DIR: tree holding cl807_wayformer_noise_production/code and cl471_wayformer_training/cl787_stage_a\n'
     '  (default: two levels above this file, i.e. T5 on the PC; on 142 the gate bundle directory).\n'),
    ('T5 = HERE.parents[2]\n',
     "T5 = Path(sys.argv[sys.argv.index('--t5') + 1]).resolve() if '--t5' in sys.argv else HERE.parents[2]\n"),
    ('def record_for(position, wid, **override):\n'
     '    z, p, m, g, s = evidence(position)\n'
     "    fields = dict(identity=IDENTITY, scope='rehearsal', position=position, wid=wid, ordinal=ORDINALS.get(wid, 0),\n"
     '                  zero=z, positive=p, markers=m, groups=g, pseudo=s)\n',
     'OVERRIDES = {\'identity\', \'scope\', \'ordinal\', \'zero\', \'positive\', \'markers\', \'groups\', \'pseudo\'}\n\n\n'
     'def record_for(position, wid, *, as_position=None, as_wid=None, **override):\n'
     '    unknown = set(override) - OVERRIDES\n'
     '    if unknown:\n'
     "        raise TypeError(f'record_for: unknown override {sorted(unknown)}')\n"
     '    z, p, m, g, s = evidence(position)\n'
     "    fields = dict(identity=IDENTITY, scope='rehearsal', position=position if as_position is None else as_position,\n"
     '                  wid=wid if as_wid is None else as_wid, ordinal=ORDINALS.get(wid, 0),\n'
     '                  zero=z, positive=p, markers=m, groups=g, pseudo=s)\n'),
    ("record_for(2, 'w_charlie', position=1)", "record_for(2, 'w_charlie', as_position=1)"),
]

for old, new in EDITS:
    count = text.count(old)
    if count != 1:
        raise SystemExit(f'expected exactly one occurrence, found {count}: {old[:70]!r}')
    text = text.replace(old, new)

data = text.encode('utf-8')
with TARGET.open('xb') as handle:
    handle.write(data)
print('test_cl807_shard_records_r3.py', sha256(data).hexdigest(), len(data))
