"""Edits of my own test: a scene in the converter's dictionary class, one of 410 tracks with its time, an MTR input that is not in the ego frame."""
from pathlib import Path

P = Path('C:/Users/12254/AppData/Local/Temp/claude/s/424216203035/scratchpad/w/final_read/labels/new/test_labels41.py')
s = P.read_bytes().decode('utf-8')
for old, new in (
    ("[scene(i, n, i != 3, d) for i, (n, d) in enumerate([(12, np.float32), (12, np.float32), (5, np.float64), (9, np.float32), (60, np.float32), (45, np.float64), (0, np.float32)])]",
     "[scene(i, n, i not in (3, 6), d) for i, (n, d) in enumerate([(12, np.float32), (12, np.float32), (5, np.float64), (9, np.float32), (409, np.float32), (45, np.float64), (0, np.float32)])]"),
    ("PROTO = b'''", "def kept(s):\n"
     "    \"\"\"The bytes of a scene whose converter kept its dictionary class; the class is gone when they are read.\"\"\"\n"
     "    name = 'metadrive.scenario.scenario_description'\n"
     "    module = types.ModuleType(name)\n"
     "    module.ScenarioDescription = type('ScenarioDescription', (dict,), dict(__module__=name))\n"
     "    sys.modules.update({name: module, 'metadrive': types.ModuleType('metadrive'), 'metadrive.scenario': types.ModuleType('metadrive.scenario')})\n"
     "    try:\n"
     "        return pickle.dumps(module.ScenarioDescription(s), protocol=pickle.HIGHEST_PROTOCOL)\n"
     "    finally:\n"
     "        for k in (name, 'metadrive', 'metadrive.scenario'):\n"
     "            del sys.modules[k]\n\n\nPROTO = b'''"),
    ("pickle.dumps(s if asked is None else asked[i], protocol=pickle.HIGHEST_PROTOCOL))",
     "(kept if i == 2 else lambda x: pickle.dumps(x, protocol=pickle.HIGHEST_PROTOCOL))(s if asked is None else asked[i]))"),
    ("import time\nfrom collections", "import time\nimport types\nfrom collections"),
    ("case('states one frame late', 'label_frame')", "case('ego heading of the file turned by 1 degree, standing and alone', 'label_frame')(one(6, lambda s, a: turned(s, 1)))\ncase('states one frame late', 'label_frame')"),
    ("    # a wrong file under a right digest\n",
     "    big = max(range(len(scenes)), key=lambda i: len(scenes[i]['tracks']))\n"
     "    at = time.perf_counter()\n"
     "    t.source.window(t.source.asked[big])\n"
     "    say(True, 'one window of %d tracks, %d bytes' % (len(scenes[big]['tracks']), Path(t.source.scenes[scenes[big]['id']]['path']).stat().st_size), '%.0f ms' % (1e3 * (time.perf_counter() - at)))\n\n"
     "    # a wrong file under a right digest\n"),
    ("    def early(name, want, change):\n        e = change(json.loads(json.dumps(entry)))\n        t = truth(folder / ('run_early_' + name.replace(' ', '_')), src, e)\n",
     "    def early(name, want, change, src=src):\n        e = change(json.loads(json.dumps(entry)))\n        t = truth(folder / ('run_early_' + name.replace(' ', '_')), src, e)\n"),
    ("            make.k = getattr(make, 'k', 0) + 1\n", ""),
    ("    print('wrong:', bad)\n",
     "    other = copy.copy(src)\n"
     "    h, seen = src.history[0]\n"
     "    h = h.copy()\n"
     "    a = np.arctan2(h[:, :, 33], h[:, :, 34]) + math.radians(1)\n"
     "    h[:, :, 33], h[:, :, 34] = np.sin(a), np.cos(a)\n"
     "    other.history = [(h, seen), *src.history[1:]]\n"
     "    early('an MTR input that does not look along the ego', 'label_frame', lambda e: e, other)\n"
     "    print('wrong:', bad)\n")):
    assert s.count(old) == 1, (s.count(old), old[:60])
    s = s.replace(old, new)
P.write_bytes(s.encode('utf-8'))
