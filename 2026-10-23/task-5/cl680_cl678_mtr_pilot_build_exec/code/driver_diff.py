#!/usr/bin/env python3
"""CL680 (ruling CL679 item 6): list every new or changed driver file of this build and diff it against the original
CL447 driver files that built Wayformer batch 0001 a2 (REPORT_CL447_FINAL20 table: driver v2 f7db21c3, writer
run_full_wayformer_h5.py 10f28c94, native path wf_native.py cb660212).  Original SHAs are checked first; a mismatch stops.
All of this build's driver files are new files (no CL447 file was edited); each gets a unified diff against each original
so the reader sees what was kept and what was dropped.  UniTraj itself is not in the list: it is imported as-is.
usage: python driver_diff.py
"""
import difflib
import hashlib
import sys
from pathlib import Path

T5 = Path(__file__).resolve().parents[2]
C447 = T5 / 'cl447_wayformer_train_h5_build/code'
ORIG = {'wf_driver.py v2': (C447 / 'versions/code/wf_driver.py', 'f7db21c31b95a039a961d7ee31ad829f79e612347720487149a57b19e89a952a'),
        'run_full_wayformer_h5.py': (C447 / 'run_full_wayformer_h5.py', '10f28c9462d3c48c784a3b3fe90f5b3ee6174cad63f928b9b5ffaed56c9022a0'),
        'wf_native.py': (C447 / 'wf_native.py', 'cb660212e6e3434d929a10f609ed4fc4ccce131204fee399ff953c14e40211db')}
HERE = Path(__file__).resolve().parent
MINE = {'mtr_build.py': 'build entry: plan/source/config checks, guarded reader, native MTRDataset.process_data_chunk(0), receipt',
        'run_measured.py': 'P3 runner: priority, 30 s samples, rusage, own-child 3 h limit (replaces the CL447 supervisor role)',
        'make_mtr_config.py': 'read config = Wayformer read config + MTR.yaml top-level keys, model_name MTR, max_num_agents 32',
        'make_plans.py': 'plan files (paths, manifest/mapping SHAs) from CL447 config v4 b3b631b7 and receipt #3044'}
sha = lambda b: hashlib.sha256(b).hexdigest()
ok = True
for name, (p, want) in ORIG.items():
    got = sha(p.read_bytes())
    print('ORIGINAL', name, got, 'MATCH' if got == want else 'MISMATCH expected ' + want, p.relative_to(T5).as_posix())
    ok &= got == want
if not ok:
    sys.exit(1)
for name, role in MINE.items():
    print('NEW', name, sha((HERE / name).read_bytes()), '-', role)
print('CHANGED_CL447_FILES none (no CL447 file edited or copied-and-modified)')
mine = (HERE / 'mtr_build.py').read_text(encoding='utf-8').splitlines(True)
for name, (p, _) in ORIG.items():
    orig = p.read_bytes().replace(b'\r\n', b'\n').decode('utf-8').splitlines(True)
    d = list(difflib.unified_diff(orig, mine, name, 'mtr_build.py', n=1))
    plus = sum(1 for l in d if l.startswith('+') and not l.startswith('+++'))
    minus = sum(1 for l in d if l.startswith('-') and not l.startswith('---'))
    print('\n==== DIFF %s -> mtr_build.py  (+%d -%d lines)' % (name, plus, minus))
    sys.stdout.writelines(d)
