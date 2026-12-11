"""Read, parse and freeze source drafts without importing or running any production module."""
import ast
import difflib
import hashlib
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent
NEW = ("formal_contract.py", "formal_model.py", "formal_phases.py", "production_entry.py",
       "probe_241_DRAFT.sh", "run_241_operation_DRAFT.sh")


def sha(data):
    return hashlib.sha256(data).hexdigest()


def ensure(label, observed, expected=True):
    print(f"{label}: observed={observed!r} expected={expected!r}", flush=True)
    if observed != expected:
        raise ValueError(label)


def write(name, blob):
    with (ROOT / name).open("xb") as stream:
        stream.write(blob)
    return sha(blob)


def has(text, *needles):
    return all(word in text for word in needles)


def main():
    baseline = json.loads((ROOT / "records/baseline.json").read_bytes())
    ensure("reviewed source count", len(baseline["copies"]), 59)
    sources = dict(baseline["copies"])
    for name, row in sources.items():
        content = (ROOT / name).read_bytes()
        ensure(name, sha(content), row["sha256"])
    drafts = {name: (ROOT / name).read_text(encoding="utf-8") for name in NEW}
    for name in NEW:
        data = (ROOT / name).read_bytes()
        if name.endswith(".py"):
            ast.parse(data, filename=name)
        else:
            ensure("LF shell draft " + name, b"\r" not in data and data.startswith(b"#!/bin/bash\n"))
        sources[name] = {"sha256": sha(data), "path": None}
        print(f"new draft {name}: SHA-256 {sources[name]['sha256']}")
    contract, model, phase, parent = (drafts[name] for name in NEW[:4])
    ensure("real loader and consumer", has(model, "model_adapter.load_checkpoint_model(", "adapter.torch",
          "PinnedUniTraj(root, source_map)", 'ledger.run_ledger(cache, str(dest), adapter, 128)'))
    ensure("CL135 and CL143 consumers", has(model, "cl135.check(", "cl135.cmp403(", "cl143.build_groups(",
          "cl143.run_group(", "check(repeat,", "B10_amplitudes_disclosed"))
    ensure("no compiled draft fixture import", all("fixtures/model_forward.py" not in text for text in drafts.values()))
    ensure("purpose preconditions", has(phase, "approved_for_real_read", "pre_spend_review", "coordinator.approve_identity(",
          "coordinator.approve_f3(", "coordinator.run_f3_after_audit(", "coordinator.score_after_audit("))
    ensure("durable event before H5 fd", phase.index("sync_directory(registry)") < phase.index("self.raw = os.fdopen("))
    ensure("unopened H5 in offline branch", "ProductionTruth" not in phase.split('if phase == "offline_reconcile":')[1].split(
           'purpose = "minimum_usability_gate"')[0])
    ensure("P6 and target boundary", has(parent, "child.wait(", "P6_local_after.json", "final_writers(op, output)")
           and has(contract, "newslab-server-241", "disjoint(roots)", "p6-three-location-list-v1"))
    ensure("scope and source lock pinned", has(drafts["run_241_operation_DRAFT.sh"], "entry_sha", "--site-sha",
          "--operation-sha", "--source-lock-sha", "-I -B -X utf8"))
    patch = []
    for name, contents in drafts.items():
        patch.extend(difflib.unified_diff([], contents.splitlines(keepends=True), fromfile="/dev/null",
                                          tofile="cl770_production_binding_prep_01/" + name))
    diff = write("PRODUCTION_SOURCE_DIFF_r2.patch", "".join(patch).encode())
    model_lock = {"state": "draft_static_only", "previous_cpu_acceptance": "292a38592fa3268f890f72173b9b380e333dfc20661ce7718e5ad4ad263665d7",
                  "source_diff_sha256": diff, "sources": sources,
                  "open_bindings": ["target_mounts_and_packages", "UniTraj_transitive_sources", "per_arm_source_originals",
                                    "approved_site", "approved_operation", "candidate_and_lineage", "P6", "real_B3"]}
    lock = write("PRODUCTION_SOURCE_LOCK_r2.json", (json.dumps(model_lock, indent=2, sort_keys=True) + "\n").encode())
    print(f"STATIC_PASS copied_sources=59 new_drafts={len(NEW)} lock={lock} diff={diff} target_operations=0")


if __name__ == "__main__":
    main()
