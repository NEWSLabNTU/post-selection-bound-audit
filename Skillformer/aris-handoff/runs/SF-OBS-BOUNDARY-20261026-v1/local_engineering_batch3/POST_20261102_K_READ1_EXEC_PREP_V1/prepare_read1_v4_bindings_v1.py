"""Local-only full_v2 plan rebinding for truthful coexistence evidence v1."""
import argparse
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import k_read1_common_v4 as c


def prepare(out):
    out.mkdir()
    old = c.HERE / "FULL_V2_B1_ROUND1"
    for action, expected in (("upload", "eca45c85ff8cba45ceaa3f4bb6ef011600fe88470642429de5ef619ca7a2d072"),
                             ("read", "e2241e1d118c93b717a32f7ff2ab18eab981ef351a3541dd3089002e5d9a6494")):
        plan = json.loads(c.read_pin({"path": str(old / ("full_v2_"+action+"_plan_v3.json")), "sha256": expected}))
        before = dict(plan)
        plan["chain_sha256"] = {name: c.sha(c.HERE / name) for name in c.FILES}
        c.require({k:v for k,v in before.items() if k != "chain_sha256"}
                  == {k:v for k,v in plan.items() if k != "chain_sha256"}, "non-chain plan field changed")
        path = out / ("full_v2_"+action+"_plan_v4.json")
        c.new_json(path, plan)
        c.load_plan({"path": str(path), "sha256": c.sha(path)})


if __name__ == "__main__":
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--output", type=Path, required=True)
    a = p.parse_args()
    prepare(a.output.resolve())
