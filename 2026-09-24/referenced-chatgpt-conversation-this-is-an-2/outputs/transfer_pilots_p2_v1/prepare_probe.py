"""Read-only local discovery plus an explicit native top-one probe spec.

No torch import, checkpoint deserialization, GPU inference or model enabling.
The last checkpoint is a candidate based on the reproduction README's protocol.
"""
import argparse
import hashlib
import json
from pathlib import Path


def sha256(path):
    digest = hashlib.sha256()
    with Path(path).open("rb") as handle:
        for chunk in iter(lambda: handle.read(1024 * 1024), b""):
            digest.update(chunk)
    return digest.hexdigest()


def collect(root):
    records = []
    for path in sorted(root.rglob("*.ckpt")):
        if not path.is_file():
            continue
        versions = [p for p in path.relative_to(root).parts if p.startswith("version_")]
        records.append(dict(path=str(path.resolve()), version=versions[-1] if versions else None,
                            bytes=path.stat().st_size, sha256=sha256(path)))
    return records


def write_once(path, value):
    text = json.dumps(value, ensure_ascii=False, indent=2) + "\n"
    if path.exists():
        if json.loads(path.read_text(encoding="utf-8")) != value:
            raise FileExistsError(f"Existing file has different contents; preserve it: {path}")
        return
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("x", encoding="utf-8") as handle:
        handle.write(text)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--root", required=True)
    parser.add_argument("--output", required=True)
    args = parser.parse_args()
    root = Path(args.root).expanduser().resolve()
    output = Path(args.output).expanduser().resolve()
    source = root / "Wayformer" / "wayformer.py"
    if not source.is_file():
        raise FileNotFoundError(f"Native Wayformer source is absent: {source}")
    checkpoints = collect(root)
    if not checkpoints:
        raise FileNotFoundError(f"No local checkpoint in candidate project: {root}")
    versions = sorted({r["version"] for r in checkpoints if r["version"]})
    last_candidates = [r for r in checkpoints if Path(r["path"]).name == "last.ckpt"]
    print("Candidate source:", root)
    print("Versions found in this project:", versions)
    for r in checkpoints:
        print(f"  {r['version']} | {r['bytes']/1024**2:.1f} MiB | {r['path']}")
        print("    SHA256:", r["sha256"])
    if len(versions) != 1 or len(last_candidates) != 1:
        raise ValueError("Multiple/no uniquely identified run; inspect the printed inventory before choosing a checkpoint")
    selected = last_candidates[0]
    sources = {}
    for name in ("wayformer.py", "utils.py", "wf_dataset.py", "wayformer_config.py"):
        path = root / "Wayformer" / name
        if path.is_file():
            sources[str(path)] = sha256(path)
    native = source.read_text(encoding="utf-8")
    if "predict_skill" in native or "encode_gt_skill" in native:
        raise ValueError("Candidate source contains a skill-latent interface; verify its provenance")
    spec = dict(id="direct_wayformer", kind="direct_wayformer", enabled=False,
                project_root=str(root), checkpoint=selected["path"], contract_verified=False,
                expected_tensor_agents=19, predict_method="model.predict", call_with_device=True,
                predict_kwargs={"num_query": 1}, output_contract="", trajectory_path=[], xy_channels=5,
                note="Candidate only; top-one call is based on public native source. Local probe must certify output semantics.")
    report = dict(operation="local_direct_candidate_preflight", checkpoint_files=len(checkpoints),
                  scanned_project=str(root), versions=versions, checkpoints=checkpoints,
                  selected_checkpoint=selected["path"],
                  selection_reason="Reproduction README uses last.ckpt; no gain/loss values used to choose it.",
                  same_checkpoint_file_bytes=len({r["sha256"] for r in checkpoints}) == 1,
                  source_sha256=sources, weights_loaded=False, model_inference_performed=False)
    write_once(output / "preflight.json", report)
    write_once(output / "direct_spec.json", spec)
    print("Selected candidate:", selected["path"])
    print("Probe spec:", output / "direct_spec.json")
    print("Local preflight:", output / "preflight.json")
    print("No model inference performed; contract_verified remains false")


if __name__ == "__main__":
    main()
