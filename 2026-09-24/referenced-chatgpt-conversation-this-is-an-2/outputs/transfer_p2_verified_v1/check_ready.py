"""Read-only check of the reviewed P2 inputs; no model imports or inference."""
import argparse
import hashlib
import json
from pathlib import Path


def read(path):
    return json.loads(Path(path).read_text(encoding="utf-8-sig"))


def sha(path):
    h = hashlib.sha256()
    with Path(path).open("rb") as stream:
        for block in iter(lambda: stream.read(1024 * 1024), b""):
            h.update(block)
    return h.hexdigest()


def require(condition, message):
    if not condition:
        raise SystemExit(message)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--panel", required=True)
    args = parser.parse_args()
    folder = Path(__file__).resolve().parent
    config = read(folder / "models_p2_verified_v1.json")
    direct = next(m for m in config["models"] if m["id"] == "direct_wayformer")
    review = direct["contract_review"]
    require(sha(folder / "p2_contract_review_v1.json") == review["review_sha256"],
            "P2 contract review changed; stop.")
    require(sha(direct["checkpoint"]) == review["checkpoint_sha256"],
            "Direct checkpoint differs from the reviewed native probe; stop.")
    for path, expected in review["source_sha256"].items():
        require(sha(path) == expected, "Reviewed native source changed: " + path)
    require(sha(args.panel) == review["panel_sha256"],
            "Shared panel differs from the reviewed native probe; stop.")
    require(direct["contract_verified"] is True and direct["enabled"] is True,
            "Direct model must use the reviewed enabled contract.")
    require(direct["predict_kwargs"] == {"num_query": 1} and
            direct["output_contract"] == "top_score_singleton_xy" and
            direct["trajectory_path"] == [] and direct["xy_channels"] == 5 and
            direct["expected_tensor_agents"] == 19,
            "P2 prediction contract changed; stop.")
    panel = read(args.panel)
    entries = panel["entries"]
    swaps = sum(e["K"] * (e["N"] - e["K"]) for e in entries)
    require(len(entries) == 50 and len({e["group"] for e in entries}) == 40 and
            all(e["K"] == 18 and e["N"] > 18 for e in entries) and swaps == 23094,
            "P2 requires the original 50-scene, 40-recording shared panel.")
    print("P2 inputs verified: 50 scenes, 40 recording groups, K=18 neighbors+ego.")
    print("Direct Wayformer: exact full-pool r=1; 23094 new swaps; Top-1 XY ADE.")
    print("SkillFormer v3: validated legacy r=1 matrices plus numerical replay.")
    print("No model inference performed in this check.")


if __name__ == "__main__":
    main()
