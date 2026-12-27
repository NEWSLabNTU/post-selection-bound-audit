"""Stand-in records in the format the real run will have, from output already on the PC: the JSON line of the old 06/07 readbacks
(only the script name replaced) and the CL1091 listing and stat lines. They test the parser and the order of the tools; they are no evidence about the ledgers."""
import re
from pathlib import Path
H = Path(__file__).resolve().parent.parent; CP = H.parent; REC = CP / 'n0_entry/records'
for s, old in (('20261006', 'server_04_readback06.txt'), ('20261007', 'server_11_readback07.txt')):
    js = [l for l in (CP / 'dense07_concurrency/records' / old).read_text(encoding='utf-8').splitlines() if l.startswith('{')][-1]
    assert js.count('"script": "readback133.sh"') == 1; js = js.replace('"script": "readback133.sh"', '"script": "readback0607_final_01.sh"')
    ls = (REC / 'cl1091_receipts133_01.txt').read_text(encoding='utf-8').split(f'ledger_densetnt_{s}\n', 1)[1].splitlines()[:6]
    st = re.findall(r'^BEFORE (.*)$', (REC / f'cl1091_sha133_{s}_01.txt').read_text(encoding='utf-8'), re.M)[0]
    t = ['PC_START stand-in', '--- remote output ---', f'NOW 2026-12-13T14:00:00+08:00 HOST stand-in SEED {s}', *('BEFORE_LS ' + l for l in ls), 'BEFORE ' + st, js, 'AFTER ' + st, *('AFTER_LS ' + l for l in ls), 'END x', '--- end ---', 'PC_END 2026 EXIT 0']
    (H / f'outputs/standin/record_{s}.txt').open('xb').write(('\n'.join(t) + '\n').encode())
