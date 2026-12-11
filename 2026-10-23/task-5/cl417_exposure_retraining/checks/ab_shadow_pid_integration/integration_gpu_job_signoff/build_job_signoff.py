"""Generate the one review-only shadow application, job, payload and config."""

import ast
import copy
import json
from pathlib import Path
import sys
from types import SimpleNamespace

from inspect_job_basis import job_shapes, sha

HERE = Path(__file__).resolve().parent
CHECKS = HERE.parent.parent
EARLIER = HERE.parent / "integration_cpu_repair_1"
NATIVE = CHECKS / "ab_gpu_readiness_after_cpu_exit/prepared_non_authority/native_reference"
JOB_SOURCE = HERE.parent / "integration_r2/py39/job_formal_local.py"

ROOT = "/home/thsxw/cl417_exposure/ab_shadow/cl417-ab-rehearsal-20261125-exit-r1"
ATTEMPT = ROOT.rpartition("/")[2]
DDIR = ROOT + "/mx_shadow/code"
RUNTIME = ROOT + "/mx_shadow/runtime"
BASIS = "FREEZE_EQUIVALENCE_ADDENDUM_v1_SIGNED.md"
RESERVATION = 4 * 1024**3
FORMAL_CAP = RESERVATION
RUN_WAIT_S = 1740
JOB_CARD_WAIT_S = 60


def json_bytes(doc):
    return (json.dumps(doc, sort_keys=True, ensure_ascii=False, indent=2) + "\n").encode()


def bound_modules(output):
    """Reuse the installed job's pure functions without its process setup or CLI."""
    raw = JOB_SOURCE.read_bytes()
    if sha(raw) != "35665ab8bdf7baf1e921d16b10ac8ea0bdbfeb6b8c6d52f54b741151dedadd7c":
        raise ValueError("reviewed job implementation digest differs")
    names = {"config_bytes", "run_config", "decision_problems"}
    constants = {"DECISIONS", "OTHERS_POLICIES"}
    module = ast.parse(raw, filename=str(JOB_SOURCE))
    selected = [node for node in module.body
                if (isinstance(node, ast.FunctionDef) and node.name in names)
                or (isinstance(node, ast.Assign) and len(node.targets) == 1
                    and isinstance(node.targets[0], ast.Name) and node.targets[0].id in constants)]
    if len(selected) != len(names) + len(constants):
        raise ValueError("reviewed pure definitions missing")
    env = {"json": json, "PAYLOAD": output, "DDIR": output["deploy_dir"],
           "WD": output["write_domain"], "ROOTS": output["roots"]}
    exec(compile(ast.Module(body=selected, type_ignores=[]), str(JOB_SOURCE), "exec"), env)
    return env


def assemble():
    source_job, source = job_shapes()
    draft_raw = (EARLIER / "DRAFT_GPU_DYNAMIC_BINDINGS.json").read_bytes()
    if sha(draft_raw) != "97d9bc58d26b3aadf21d0b55a41746c3727660b164a358217c7f06d945d32260":
        raise ValueError("reviewed GPU draft differs")
    draft = json.loads(draft_raw)
    member_bytes = (EARLIER / "frozen_h_manifest.jsonl").read_bytes()
    if sha(member_bytes) != draft["deterministic_member_file"]["sha256"]:
        raise ValueError("approved synthetic members differ")
    basis = (HERE / "MATERIAL_ACCEPTANCE_CL417_AB.md").read_bytes()

    # Retain the v5r3 executable parameters and replace every production write/input binding.
    common = copy.deepcopy(source["common"])
    common.update(cache_path=ROOT + "/inputs/cache", write_domain=RUNTIME, exp_name=ATTEMPT,
                  h5_path_map=None, formal_stage_cap_bytes=FORMAL_CAP)
    run = copy.deepcopy(source["runs"][0])
    run.update(id=ATTEMPT, control_path=ROOT + "/control/native_stop.json")
    if run["reservation"] != RESERVATION:
        raise ValueError("native reservation differs from the reviewed 4 GiB")
    draft_jobs = draft["draft_expected_job_bindings"]
    run_values = {k: common[k] for k in ("load_num_workers", "gpu_allocator_limit_mib", "seed")
                  + tuple(k for k in common if k.startswith("budget_"))}
    run_values.update(run_identity=ATTEMPT, devices=run["devices"], budget_reservation_bytes=RESERVATION,
                      output_dir=RUNTIME + "/" + ATTEMPT, controlled_stop={"control_path": run["control_path"]})
    app = {"schema": "cl99-formal-run-application-v1", "stage_name": "autobot_training",
           "formal_stage_cap_bytes": FORMAL_CAP, "runs": [run_values]}
    frozen_roots = copy.deepcopy(draft["draft_expected_frozen_root_fields"])
    frozen_roots["roots"][0]["acceptance"] = {
        "state": "ACCEPTED", "basis": {"path": DDIR + "/frozen/" + BASIS, "sha256": sha(basis)}}
    frozen = {
        BASIS: basis,
        "formal_application.json": json_bytes(app),
        "frozen_h_manifest.jsonl": member_bytes,
        "frozen_roots.json": json_bytes(frozen_roots),
    }
    pins = {name: sha(data) for name, data in frozen.items()}
    decisions = dict(source["decisions"], run_wait_s=RUN_WAIT_S, formal_stage_cap_bytes=FORMAL_CAP)
    wait = dict(source["wait"], limit=JOB_CARD_WAIT_S, interval=5)
    gpu_target = dict(source["gpu_target"])
    for key in gpu_target:
        if key in {"index", "gpu_index"}:
            gpu_target[key] = 1
    # Exclude production-only commentary and any parent checkpoint. Preserve the native schemas.
    copied = ("schema", "host", "hostname", "interpreter", "entry_revision", "mps_name", "caps",
              "rng_sources", "target_epochs", "corun", "local_budget_basis", "rulings")
    payload = {key: copy.deepcopy(source[key]) for key in copied}
    sys.path.insert(0, str(NATIVE))
    import entry_config
    payload.update(common=common, decisions=decisions, wait=wait, gpu_target=gpu_target,
                   deploy_dir=DDIR, write_domain=RUNTIME, template=entry_config.template(),
                   parent=None, ledger=None, steps=[{"id": ATTEMPT, "kind": "run"}], runs=[run],
                   roots=draft_jobs["roots"], batch=128, samples=512)
    job_payload = json_bytes(payload)
    job = {"schema": source_job["schema"], "frozen_sha": pins, "job_payload_sha256": sha(job_payload)}
    functions = bound_modules(payload)
    problems = functions["decision_problems"]()
    if problems:
        raise ValueError(problems)
    config = functions["run_config"](run, {"frozen_sha": pins})
    values = entry_config.resolve(config, "train")
    entry_config.check_flow(values, "train", "train")
    import entry_ledger
    if set(run_values) != {"run_identity", *entry_ledger.FORMAL_ROW_FIELDS}:
        raise ValueError("native formal row fields differ")
    notes = {
        "status": "OWNER_SIGNOFF_PENDING",
        "attempt_id": ATTEMPT,
        "formal_row": run_values,
        "job_decisions": decisions,
        "job_wait": wait,
        "external_window_seconds": {"prep": 900, "watcher_card_wait": 600,
                                    "start_and_job_action": JOB_CARD_WAIT_S + RUN_WAIT_S,
                                    "post_start": 120, "capture": 60, "exit": 120},
        "resolved_training": {key: values[key] for key in (
            "seed", "data_order_seed", "learning_rate", "train_batch_size", "load_num_workers",
            "max_epochs", "accumulate_grad_batches", "train_shuffle", "drop_last", "precision",
            "strategy", "float32_matmul_precision", "local_budget", "first_seed_lineage_sha256")},
        "gpu": gpu_target,
        "synthetic_only": True,
        "no_resume": True,
        "native_software_checks": ["decision_problems", "run_config", "entry_config.resolve",
                                   "entry_config.check_flow", "entry_ledger.load_formal_application"],
    }
    return frozen, job, job_payload, config, values, notes, entry_ledger


def main():
    frozen, job, payload, config, values, notes, ledger = assemble()
    destination = HERE / "review_bytes"
    actual_app = destination / "frozen/formal_application.json"
    if destination.exists():
        raise FileExistsError(destination)
    for group in ("frozen", "job"):
        (destination / group).mkdir(parents=True)
    for name, data in frozen.items():
        (destination / "frozen" / name).write_bytes(data)
    local_values = dict(values, formal_run_application={"path": str(actual_app), "sha256": sha(frozen[actual_app.name])})
    ledger.load_formal_application(local_values)
    (destination / "job/job.json").write_bytes(json_bytes(job))
    (destination / "job/job_payload.json").write_bytes(payload)
    (HERE / "PREVIEW_NATIVE_CONFIG.json").write_bytes(json_bytes(config))
    (HERE / "JOB_PARAMETERS_FOR_SIGNOFF.json").write_bytes(json_bytes(notes))
    relative_paths = [*("frozen/" + name for name in frozen), "job/job.json", "job/job_payload.json"]
    print(json.dumps({name: sha((destination / name).read_bytes()) for name in relative_paths},
                     sort_keys=True))


if __name__ == "__main__":
    main()
