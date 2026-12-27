"""CL1017-09: derive tools/check_readback08_root_02.py from check_readback08_root.py (own tooling; refuses to overwrite).
Why: check_readback08_root.py (like dense07 check_readback.py) expects metadata adapter_sha256 to equal the 07 entry's
digest in prep133/manifest.txt. The 08 ledger runs entry_s08/predict_ledger_133.py, whose metadata writes
adapter_sha256=sha(__file__) (entry_s08 line 62), so for 08 the expected adapter digest is that file's digest. Version 02
reads it from the local entry_s08 copy and asserts it equals the ENTRY digest launch08_02.sh checks before launching.
"""
import hashlib, re
from pathlib import Path

T = Path(__file__).resolve().parent
D = T.parent
src_path = T / 'check_readback08_root.py'
src = src_path.read_bytes()
assert hashlib.sha256(src).hexdigest() == 'e854bf80a9f1e40db5b1d7f8adc16b51482e386eab9325f4a357b25988951b24', 'source differs'
text = src.decode('utf-8')
subs = [
    ('"""r2 (CL1017-09): the expected checkpoint path is under /var/tmp/thsxw_dense08_root_20261211. Otherwise dense07 check_readback.py.\n',
     '"""r2 (CL1017-09): the expected checkpoint path is under /var/tmp/thsxw_dense08_root_20261211. Otherwise dense07 check_readback.py.\n'
     'Version 02: the expected adapter digest is that of entry_s08/predict_ledger_133.py (the 08 entry), read from the local\n'
     'copy and asserted equal to the ENTRY digest in scripts_r2/launch08_02.sh. Weight digest source for 08:\n'
     'records/transfer08_root/source_transfer08.json (written by transfer08_root.py).\n'),
    ("manifest = json.loads((rd.PREP / 'manifest.txt').read_text(encoding='utf-8').splitlines()[0])['files']\n",
     "manifest = json.loads((rd.PREP / 'manifest.txt').read_text(encoding='utf-8').splitlines()[0])['files']\n"
     "import hashlib, re  # noqa: E401,E402\n"
     "D08 = Path(__file__).resolve().parents[1]\n"
     "ADAPTER08 = hashlib.sha256((D08 / 'entry_s08/predict_ledger_133.py').read_bytes()).hexdigest()\n"
     "_launch = (D08 / 'scripts_r2/launch08_02.sh').read_text(encoding='utf-8')\n"
     "assert re.search(r'\"predict_ledger_133.py\": \"' + ADAPTER08 + '\"', _launch), 'entry_s08 copy differs from the launch check'\n"),
    ("check('metadata adapter_sha256', m['adapter_sha256'], manifest['entry/predict_ledger_133.py'])\n",
     "check('metadata adapter_sha256', m['adapter_sha256'], ADAPTER08)\n"),
]
for o, n in subs:
    assert text.count(o) == 1, o[:60]
    text = text.replace(o, n)
out = T / 'check_readback08_root_02.py'
with open(out, 'x', encoding='utf-8', newline='\n') as f:
    f.write(text)
print(hashlib.sha256(text.encode('utf-8')).hexdigest(), out)
