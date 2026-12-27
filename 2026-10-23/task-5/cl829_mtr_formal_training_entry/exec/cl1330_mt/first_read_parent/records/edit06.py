import os
from pathlib import Path
Q = Path(__file__).resolve().parents[1]
def edit(name, *pairs):
    p = Q / name
    t = p.read_text('utf-8')
    for a, b in pairs:
        assert t.count(a) == 1, (name, t.count(a), a)
        t = t.replace(a, b)
    q = p.with_suffix('.new')
    q.write_text(t, 'utf-8', newline='\n')
    os.replace(q, p)
edit('rehearsal/run41.py',
     ("import issue41\nimport varied41\n", "import issue41\n"),
     ("The driver starts parent41.py", "A folder that holds generated.json = {\"root\", \"n\"} is run on that set of generated41.py; its shards are never on disk and all seeds pass.\nThe driver starts parent41.py"),
     ("    folder = base / ('varied_' + gates)\n", "    if (base / 'generated.json').exists():\n        import generated41\n        return generated41.Generated(**J(base / 'generated.json')).entries()\n    import varied41\n    folder = base / ('varied_' + gates)\n"),
     ("    print('==', name, flush=True)\n    parts = data(base, gates)\n", "    print('==', name, flush=True)\n    made = J(base / 'generated.json') if (base / 'generated.json').exists() else 'none'\n    if made != 'none':\n        gates = 'ppp'\n    parts = data(base, gates)\n"),
     ("root=str(base), files='disk', module", "root=str(base), files='disk' if made == 'none' else 'generated', module"),
     ("args=dict(faults=faults, generated='none', note", "args=dict(faults=faults, generated=made, note"),
     ("    case('the good one passes", "    good = dict(rehearsal=generated_rehearsal(base, home)) if (base / 'generated.json').exists() else {}\n    case('the good one passes"),
     ("            release, good = issue41.issue(here / 'issue', Q / 'code', parts, run='refuse', root=str(here / 'root'), **changes)\n            sha = sha or good\n",
      "            release, right = issue41.issue(here / 'issue', Q / 'code', parts, **dict(good, run='refuse', root=str(here / 'root'), **changes))\n            sha = sha or right\n"),
     ("    import shutil\n", "    if good:\n        return\n    import shutil\n"),
     ("    release, sha = issue41.issue(here / 'issue', Q / 'code', parts, run='parents', root=str(here / 'root'))\n",
      "    good = dict(rehearsal=generated_rehearsal(base, here)) if (base / 'generated.json').exists() else {}\n    release, sha = issue41.issue(here / 'issue', Q / 'code', parts, run='parents', root=str(here / 'root'), **good)\n"),
     ("def refuse(base):\n", "def generated_rehearsal(base, here):\n    hooks = HERE / 'hooks41.py'\n    return dict(root=str(base), files='generated', module=dict(path=str(hooks), sha256=H(hooks.read_bytes())),\n                args=dict(faults={}, generated=J(base / 'generated.json'), note=str(here / 'opened_labels.txt')))\n\n\ndef refuse(base):\n"))
edit('rehearsal/direct41.py',
     ("def load(parts):\n", "GENERATED = None                                         # generated41.Generated, where the shards are not on disk\n\n\ndef opened(path, pin):\n    return np.load(BytesIO(GENERATED.get(path, pin)) if GENERATED else path)\n\n\ndef made(data):\n    global GENERATED\n    f = Path(data) / 'generated.json'\n    if f.exists():\n        import generated41\n        GENERATED = generated41.Generated(**J(f))\n        return GENERATED.entries()\n    return J(Path(data) / 'parts.json')\n\n\ndef load(parts):\n"),
     ("import sys\nfrom pathlib import Path\n", "import sys\nfrom io import BytesIO\nfrom pathlib import Path\n"),
     ("        z = np.load(Path(ins['npz_root']) / w['file'])\n", "        z = opened(Path(ins['npz_root']) / w['file'], w['sha256'])\n"),
     ("        z = np.load(root / row['file'])\n", "        z = opened(root / row['file'], row['sha256'])\n"),
     ("    parts, release = J(Path(data) / 'parts.json'), J(", "    parts, release = made(data), J("),
     ("    z = np.load(seeds['truth']['path'])\n", "    z = opened(seeds['truth']['path'], seeds['truth']['sha256'])\n"))
p = Q / 'rehearsal/direct41.py'
t = p.read_text('utf-8')
assert "marks = J(seeds['annotations']['path'])" in t and "fit = J(parts['tables'][str(seed)]['fit']['path'])" in t
print('ok')
