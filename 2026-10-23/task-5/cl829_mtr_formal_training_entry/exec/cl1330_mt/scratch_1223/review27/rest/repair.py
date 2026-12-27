from pathlib import Path
H = Path(__file__).resolve().parent
t = (H / 'pkg/watch/look41.py').read_text('utf-8')
for a, b in (
 ("    return [json.loads(x) for x in p.read_bytes().split(b'\\n')[:-1] if x] if p.exists() else []\n",
  "    out = []\n    for x in p.read_bytes().split(b'\\n')[:-1] if p.exists() else ():\n        try:\n            out.append(json.loads(x))\n        except ValueError:\n            pass\n    return out\n\n\n"
  "def waiting(a, s, alive):\n    \"\"\"Can anybody still read an order to a HOLD of this seed: its last start has no EXIT, is not a closing, and its process is there.\"\"\"\n"
  "    p = max(a.glob('START_%s_*.json' % s), key=lambda p: int(p.stem[-2:]))\n    x = tuple(read(p)[0]['argv'])\n"
  "    return not (a / p.name.replace('START', 'EXIT')).exists() and x[-1] != 'close' and (alive is None or x in alive)\n"),
 ("    a, lines, codes, reached, alive = root / 'admin', [], [], [], processes()\n", "    a, lines, codes, reached, alive = root / 'admin', [], [], [], processes()\n    read(a / 'RELEASE.json')\n"),
 ("not (a / ('HANDED_%s.json' % name[:-3])).exists())\n    for s", "not (a / ('HANDED_%s.json' % name[:-3])).exists() and not (a / ('%s.json' % name[:-3].replace('prelabel', 'PRELABEL'))).exists())\n    for s"),
 ("(not safe and free < 5 and", "((free < 1 or not safe and free < 5) and"),
 ("and not (a / ('EXIT_%s' % p.name[5:])).exists() and", "and waiting(a, h['seed'], alive) and"),
):
    assert t.count(a) == 1, a
    t = t.replace(a, b)
(H / 'fixed/look41.py').write_text(t, 'utf-8', newline='\n')
x = (H / 'look_try.py').read_text('utf-8').replace("HERE / 'pkg/watch'", "HERE / 'fixed'").replace("HERE / 'pkg/watch/look41.py'", "HERE / 'fixed/look41.py'")
(H / 'look_try_fixed.py').write_text(x, 'utf-8', newline='\n')
