from pathlib import Path
p = Path('code/p5x/build_candidates_wf.py'); s = p.read_bytes().decode()
for a, b in (("def pool_rows(b, dataset, record, scene, key, sdc):", "def pool_rows(b, dataset, record, scene, key, sdc, quiet):"),
             ("    internal = dataset.preprocess(scene)\n", "    with contextlib.redirect_stdout(quiet), contextlib.redirect_stderr(quiet):\n        internal = dataset.preprocess(scene)\n"),
             ("    out = dataset.process(internal)\n", "    with contextlib.redirect_stdout(quiet), contextlib.redirect_stderr(quiet):\n        out = dataset.process(internal)\n"),
             ("        with contextlib.redirect_stdout(quiet), contextlib.redirect_stderr(quiet):\n            order, sample = pool_rows(b, dataset, record, scene, key, sdc)\n",
              "        order, sample = pool_rows(b, dataset, record, scene, key, sdc, quiet)\n")):
    assert s.count(a) == 1, a
    s = s.replace(a, b)
p.write_bytes(s.encode())
