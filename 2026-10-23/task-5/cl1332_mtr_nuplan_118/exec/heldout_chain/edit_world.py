from pathlib import Path
p = Path(__file__).with_name('make_world_dev.py')
s = p.read_text(encoding='utf-8')
for a, b in (("import sys\nimport time\nfrom concurrent", "import sys\nimport threading\nimport time\nfrom concurrent"),
             ("STANDIN = dict(seed", "INDEXED = threading.Event()\nSTANDIN = dict(seed"),
             ("        while not (ROOT / ('ledgers/apply_%d/index/INDEX.json' % base)).exists():\n            time.sleep(5)\n        time.sleep(2)\n", "        if not INDEXED.wait(14400):\n            raise SystemExit('the index of 06 never came')\n"),
             ("        say('INDEX_ROUTES_SAME', s,", "        del a, b\n        if s == SYSTEMS[0]:\n            INDEXED.set()\n        say('INDEX_ROUTES_SAME', s,")):
    assert s.count(a) == 1, a
    s = s.replace(a, b)
compile(s, 'w', 'exec')
p.write_bytes(s.encode('utf-8'))
