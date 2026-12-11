"""Local-only B1 plan rebinding and fixed-timeline sanity certificate."""
import argparse
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import k_read1_common_v3 as c


def pin(path):
    return {"path": str(path.resolve()), "sha256": c.sha(path)}


def prepare(out):
    out.mkdir()
    old = c.HERE / "FULL_V2"
    for action, expected in (("upload", "ab1a2f8cd3bbff0af9e176f872a574e6b8a0b2c11741cb57863f62b95465bfac"),
                             ("read", "ff585145868415c6987d5cc30811ee26fe6b0b347592e618313d20494363fad8")):
        plan = json.loads(c.read_pin({"path": str(old / ("full_v2_"+action+"_plan.json")), "sha256": expected}))
        plan["chain_sha256"] = {name: c.sha(c.HERE / name) for name in c.FILES}
        path = out / ("full_v2_"+action+"_plan_v3.json")
        c.new_json(path, plan)
        c.load_plan(pin(path))
    sanity_spec_path = c.HERE / "BUNDLES_V3" / "sanity_spec.json"
    spec = json.loads(c.read_pin({"path": str(sanity_spec_path),
        "sha256": "838034e0461c01ade7ae9bd3f8ad4c0151445aacb6330db6071cd951abb79449"}))
    action = json.loads(c.read_pin({"path": str(old / "full_v2_certificate_action.json"),
        "sha256": "be5868a71acf3922f6f8fe0c44b93d648e63b1a79951a4f742d21175d67afaa5"}))
    action["parents"] = [x for x in spec["parents"] if x["role"] in spec["d2_roles"]]
    action["action_id"] = "read1_B1_round1_real_sanity_certificate"
    action_path = out / "sanity_certificate_action_v1.json"
    action_path.write_bytes(c.canon(action).rstrip(b"\n"))
    cert_tool = c.HERE.parent / "POST_20261102_K_PREP_TOOLS_V1" / "formal_anchor_timeline_certificate_v1.py"
    cert = c.load_exact(cert_tool, "889319dbbcd081a378a3d3b1001b3c114b00fa03c8a6f3f53742c033a27285cb", "kr1_B1_cert")
    validated, limits, _ = cert.load_spec(action_path, c.sha(action_path))
    (out / "sanity_certificate_v1.json").write_bytes(cert.run(validated, limits))


if __name__ == "__main__":
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--output", type=Path, required=True)
    args = p.parse_args()
    prepare(args.output.resolve())
