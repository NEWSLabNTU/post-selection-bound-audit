"""Replay A, then verify r2 against this batch's saved register and original inputs."""
import json
import os
import subprocess
import sys
from pathlib import Path
from input_snapshot import changes, snapshot
from build_register import ROOT, OUT, sha

R=OUT/"records"
def run(script,log):
    with (R/log).open("xb") as raw:
        proc=subprocess.run([sys.executable,"-B",str(script)], stdout=raw,stderr=subprocess.STDOUT,
                            env=dict(os.environ,PYTHONIOENCODING="utf8"))
    if proc.returncode:
        print((R/log).read_text(encoding="utf8"))
        raise SystemExit(proc.returncode)
def save(name, obj):
    with (R/name).open("x",encoding="utf8") as f: json.dump(obj,f,ensure_ascii=False,indent=2)
base=json.loads((R/"B_before.json").read_text(encoding="utf8"))
frozen=[OUT/"ACCEPTANCE_PLAN_r2.md",OUT/"make_tables_r2.py",OUT/"RESULTS_REGISTER.csv",OUT/"selftest/acceptance.py",
        R/"render_replay.py",R/"check_delivery_r2.py",Path(__file__)]
ids={p.name:sha(p.read_bytes()) for p in frozen}
save("render_before.json",ids)
run(R/"render_replay.py","A_render_r2.txt")
assert (R/"A_render_r2.txt").read_text(encoding="utf8").splitlines()[-1]=="RESULT: PASS"
prior=changes(base,snapshot(ROOT))
save("render_input_before.json",prior)
assert not prior, prior
run(OUT/"make_tables_r2.py","B_render_r2.txt")
run(R/"check_delivery_r2.py","B_render_check_r2.txt")
audit=json.loads((R/"delivery_check_r2.json").read_text(encoding="utf8"))
after=changes(base,snapshot(ROOT))
save("render_after.json",{"input_differences":after,"sha256":{p.name:sha(p.read_bytes()) for p in frozen}})
assert not after and ids=={p.name:sha(p.read_bytes()) for p in frozen}
for lang,c in audit["tables"].items():
    print(lang,c)
    assert c["references"]==c["rendered_cells"] and not any(c[k] for k in ("untraced","coordinate_or_value_errors","label_variants"))
print("RESULT: PASS")

