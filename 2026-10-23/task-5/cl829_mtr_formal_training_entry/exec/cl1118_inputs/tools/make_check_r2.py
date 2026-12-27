"""m1_m5_check_r2 = r1 with all five placeholders of the seed-08 template filled (r1 filled three), as fill_s08_r2.py does; the two others come from the copied run identity."""
from pathlib import Path
d = Path(__file__).resolve().parent; s = (d / "m1_m5_check_r1.py").read_text(encoding="utf-8")
a = '("__CKPT_SHA__", h["model"]["checkpoint_sha256"])):'; assert s.count(a) == 1
s = s.replace(a, '("__CKPT_SHA__", h["model"]["checkpoint_sha256"]), ("__CKPT_NAME__", h["model"]["checkpoint"].rsplit("/", 1)[1][:-len(".replica")]), ("__SOURCE_RECEIPT__", re.search(r\'"source_receipt": ?"([^"]*)"\', (I / "copies/139__s08_formal__RUN_IDENTITY.json").read_text(encoding="utf-8")).group(1))):')
with open(d / "m1_m5_check_r2.py", "x", encoding="utf-8", newline="\n") as f: f.write(s)
