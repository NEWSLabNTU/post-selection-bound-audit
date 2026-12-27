from pathlib import Path
p = Path("test_two_cards_pc.py"); s = p.read_bytes().decode("utf-8")
for a, b in ((".split(\" \")[2] == \"06_zero32\"", ".split(\" \")[1] == \"06_zero32\""),
             ("three zero segments verified and placed, nothing left in the writing folders", "three zero segments verified and placed, no segment left in the writing folders, one card receipt per segment there"),
             ("and not [x for d in (out / \"s06_zero/zero\").glob(\"writing_*\") for x in d.iterdir()], segs)", "and sorted(x.name for d in (out / \"s06_zero/zero\").glob(\"writing_*\") for x in d.iterdir()) == [\"HOST_CHECK_%s.json\" % x for x in segs], segs)")):
    assert s.count(a) == 1, a
    s = s.replace(a, b)
Path("test_two_cards_pc_r2.py").write_bytes(s.encode("utf-8")); print("written")
