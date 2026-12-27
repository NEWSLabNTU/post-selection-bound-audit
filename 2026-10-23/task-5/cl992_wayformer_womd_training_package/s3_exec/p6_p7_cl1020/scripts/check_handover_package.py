"""The package to be deployed holds exactly the bytes that passed rehearsal 03; the config names the registered paths."""
import hashlib, io, json, re, tarfile
from pathlib import Path
D = Path(__file__).resolve().parents[1]
sha = lambda b: hashlib.sha256(b).hexdigest()
text = (D / 'release_handover_s06/deploy_and_start_handover_241.sh').read_text()
code, pack = ({m.name: t.extractfile(m).read() for m in t.getmembers()} for t in (tarfile.open(fileobj=io.BytesIO(bytes.fromhex(h))) for h in re.findall(r"fromhex\('([0-9a-f]+)'\)", text)))
console = (D / 'records/REHEARSAL_P7G_03_console.txt').read_text(encoding='utf-8')
ran = dict(reversed(l.split()[1:]) for l in console.splitlines() if l.startswith('CODE '))
ship = {n: sha(b) for n, b in code.items() if n.endswith('.py')}
assert 'RESULT PASS 70/70' in console and ship == ran and len(ran) == 17, 'code differs from the rehearsal'
sent = re.findall(r"fromhex\('([0-9a-f]+)'\)", (D / 'scripts/rehearse_p7g_03.sh').read_text())
with tarfile.open(fileobj=io.BytesIO(bytes.fromhex(sent[0]))) as t:
    old = {m.name: t.extractfile(m).read() for m in t.getmembers()}
for n in ('handover.py', 'make_p7g_release.py', 'CONFIG_SEED_06.json'):
    assert old['handover/' + n] == pack[n], n
released = dict(reversed(l.split('  ')) for l in (D / 'release_p7f/CODE_MANIFEST.sha256').read_text().splitlines())
changed = sorted(n for n in ship if ship[n] != released.get(n))
assert changed == ['action_ledger.py', 'noise_r30.py', 'waiter.py'] and set(released) < set(ship), changed
print('CHECK PASS code and package equal rehearsal 03; changed against the released folder:', changed)
