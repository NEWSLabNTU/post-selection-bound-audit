# -*- coding: utf-8 -*-
"""Stage v21: stage v20 plus the E-nf purpose (package 2c, 2026-11-14; PACKAGE2C_ENF_DESIGN_V3.md section 4, design
PASS CODEX_REVIEW_ATTEMPT26). Derived from the frozen stage v20 (2227e6a2...) by P2C_BUILD_PARTS/derive_stage_v21.py.
Stage v20 stays frozen and in use for batch E; v21 is used only for E-nf. Changes, and nothing else:
- closure: adds formal_enf_eval_v1.py and enf_count_v1.py;
- purpose enf_readonly_eval: exactly one run "enf" at max_parallel 1, no continuation; check_batch_enf / run_scope_enf
  gate it with formal_enf_eval_v1.enf_gate (no training block, no codec-1 check, no recorder, D6 or E-det rule);
  the spec's plan pin equals the request's e_plan pin and its predecessor is null;
  run_one calls supervise_and_accept_enf; a non-zero child exit is OTHER_FAILURE without reading training artifacts;
- E purposes behave exactly as in v20.

v20 text follows.

Authenticated entry for batch E (stage v20, stage name `stage2_batch`); derived from the frozen stage v19 (6d04f344...)
by P2B_BUILD_PARTS/derive_stage_v20.py (package 2b, 2026-11-14; PACKAGE2B_DESIGN_ADDENDUM_V3.md sections 5 and 7, design
PASS CODEX_REVIEW_ATTEMPT20). Stage v19 stays frozen and in use for the pre-U calibration batch.

v20 changes, and nothing else:
- Closure: entry v3, lock_q_grid_v3 and eng_gates_v3 replace entry v2, lock v2 and gates v2; e_roster_v2 and
  e_attempt_schema_v2 join e_roster_v1 and e_attempt_schema_v1, which the unchanged u_approval_check_v2 imports;
  every import of the replaced modules follows.
- Purpose engineering_coverage_E only, plan schema skillformer_e_plan_v3; the calibration purpose stays with v19.
  Schemas skillformer_stage2_batch_v3 / _state_v3 / _result_v3.
- Parallelism (user decision 2026-11-14T10:13:32Z, "只 E-det 并行，其余串行"): the E-det pair at max_parallel 2 with
  edet_pair_parallel_authorized (as v19); any other batch at max_parallel 2 only for segments Q2a/Q2b and only when
  every run's authorization carries the same e_two_lane_triple_state_sha256 (the local COMPLETE_VALID triple state
  with release 2, edet_triple_state_v1; local check authoritative, server checks consistency). Q1 and Q1c run at 1.
The E-nf purpose (C10, enf_readonly_eval) is a later stage version; its counting core is P2B/enf_count_v1.py.

v19 text follows.

Authenticated entry for step-2 batches (stage v19, stage name `stage2_batch`); derived from stage v18.

v19 (2026-11-14, package 1 round 2; Codex P1 round 1 findings 1, 2, 4, 5, 6, 7, the two integration notes, the
ENGINEERING_DECISIONS_V1 decisions 4, 5, 6 and 13, and the 2026-11-13 user decisions: coexistence relaxation,
amendment v6.1, two-tier OOM):
- Closure (findings 1, 4, 5, 7; decision 4). REVIEWED pins boundary v17, run v17, trainer v8, failure_kind_v1, entry
  v2 with its five modules (u_approval_check_v2, e_roster_v1, e_attempt_schema_v1, lock_q_grid_v2, eng_gates_v2) and
  artifacts v8; boundary v16, run v16, trainer v7, entry v1, u_approval_check_v1 and artifacts v7 leave the
  closure. The a4_action_wire_v3 pin is the 241 copy (b1286507...), which plan gate v6 imports on 241. load_closure
  requires every pin to be 64 hex (an unfrozen "PIN_AFTER_FREEZE" pin is refused); the round-2 files were frozen on
  2026-11-14.
- Purposes (amendment v6.1). `engineering_coverage_E` (E plans, schema skillformer_e_plan_v2) and `u_calibration_2h`
  (the separately approved pre-U calibration batch, schema skillformer_ucal_plan_v1; not batch E and never E
  evidence). The batch purpose must match every run's authorization purpose and plan kind.
- Real batch check (finding 2; design 6). check_batch gates every run through entry v2 and then requires:
  - one plan SHA, one segment (entry v2's e_identity), one Q lock SHA or none, one GPU cap, one recorder block equal
    to boundary v17's RECORDER_BLOCK (finding 4: each run's validated block is kept in the batch state);
  - each stage run_id equal to its plan row id (e_run_id); distinct attempt ids and output directories, each output
    directory named `training` (so artifacts v8's returned paths resolve under its parent) and outside the batch
    directory;
  - E-det segments: the composition of e_roster_v1.check_edet_batch: the pair {edet_pair_a, edet_pair_b} at
    max_parallel 2, admitted only when every run's authorization carries `edet_pair_parallel_authorized: true`
    (pending user matter "parallelism"; nothing here grants it), or the solo run alone at max_parallel 1; other
    batches keep max_parallel from the approved spec (build brief: not decided here);
  - E batches: spec order follows DD5 D6 (e_roster_v1.check_d6_order); calibration rows are not D6 rows;
  - continuation (decision 8): the spec names a pinned continuation record or null. A record (schema
    skillformer_e_continuation_v1) binds the plan SHA and segment and gives, for listed batch rows, their attempt
    history (e_attempt_schema_v1) and tier-B rulings; every listed history must be requeue-eligible
    (eng_gates_v2.requeue_eligible: no attempt, a never-started last attempt, or a verified OOM within the
    registered single retry), and the new attempt id must not repeat one in it. Rows the record does not list are
    first attempts; the local ledger check that produced the spec is authoritative, the server checks consistency.
- Spawn-clock rules of stage v17r (decision 6; they fixed real 241 issues in the rerun chain):
  - the scheduler takes both supervised deadlines from arguments (monotonic and UTC) and derives neither;
  - stamp-then-spawn: before each admission one paired (monotonic, UTC) sample is taken and evaluated: clock
    consistency (|UTC remainder - monotonic remainder| <= 1 s) takes precedence, then the supervised deadline in
    both clocks and the run's authorization expiry must each leave at least the run's T + 660 s;
  - run-one refuses before any data, GPU or output access if it starts more than 60 s after the stamp or a deadline
    leaves less than T + 600 s (exit 5); exit 5 is readmitted like exit 3 and counts toward max_admissions;
  - each admission records its guard sample, monotonic start and end, and its own overdue flag.
  Never-started statuses stay the three of e_attempt_schema_v1 (NOT_STARTED_GPU / _DEADLINE / _PAUSED); the cause is
  disclosed in `not_started_cause` (GPU, DEADLINE, PAUSED, SPAWN_LATE, CLOCK_INCONSISTENT). A clock stop or an
  exhausted spawn-late run is NOT_STARTED_DEADLINE with its cause and the stop sample (deviation from v17r, whose
  CLOCK_INCONSISTENT_NOT_SPAWNED / NOT_STARTED_SPAWN_LATE literals the frozen attempt schema does not carry).
- run-one (finding 5 and integration note NB(b)). The route into training is run v17 `supervise_and_accept` (bounded
  child and parent acceptance in one try, run-written failure records). Before anything else run-one reads the batch
  state under a cap and requires `scheduler_pid == os.getppid()` with batch_status RUNNING, so a manual or after-batch
  invocation exits 2 before touching data or the GPU. The pre-training GPU refusal translation (exit 3) is v18's.
- Failure classification (findings 5, 7). A child that ends with any exit other than 0 or a pre-training refusal
  (3/5 without a training directory) is classified on the server by artifacts v8 `failed_run_evidence` (curve,
  failure record, rescale log, provenance when present, the observed checkpoint.pt SHA and the prefix listing; no
  recorder files here): ACCEPTED evidence with class NUMERIC is NUMERIC_FAILURE; anything else (OTHER, missing or
  invalid evidence, latched-incomplete numerical evidence, an overdue child) is OTHER_FAILURE. Either pauses the
  batch as in v18 (decision 5, option A: batch_status PAUSED_AFTER_FAILURE inside a COMPLETE outcome). Retry and
  tier-A/B OOM decisions are never made here: they belong to eng_gates_v2 on the returned evidence.
- Terminal-state invariant (integration note NB(a); design 3(iii)-(iv)). After the loop every row still pending
  becomes NOT_STARTED_PAUSED (pause set) or NOT_STARTED_DEADLINE; before batch_result.json is written every status
  must be in SCHEDULER_TERMINAL, NOT_STARTED_PAUSED appears only under a pause, the pause names a failed row, and every
  never-started row has only exit-3/5 admissions and no training directory. A violation exits 2 without a result.
- Admission (coexistence relaxation, 2026-11-13): free GPU memory minus the unallocated part of our running runs'
  caps must cover the cap plus GPU_MARGIN_MIB; other users' processes never block and are never signalled.
Process groups, overdue handling, bounded child logs and the state files are v18's.

Stage v18 text follows (its v17 text is in a4_remote_stage_v18.py).

v18: purpose engineering_coverage_E; 1 to 23 runs of one approved E plan with one GPU cap; max_parallel 1 or 2;
pause after a verified failure (NUMERIC_FAILURE / OTHER_FAILURE); queued runs and later GPU refusals become
NOT_STARTED_PAUSED; running children finish normally; exit 3 without a training directory is readmitted.
"""
from __future__ import annotations

import argparse
import hashlib
import json
import math
import os
import signal
import subprocess
import sys
import time
from datetime import datetime, timezone
from pathlib import Path

PIN_AFTER_FREEZE = "PIN_AFTER_FREEZE"
REVIEWED = {
    "formal_a4_calibration_plan_gate_v1.py": "63432646652b1a460b9ef1d4550145ee849b9a168234396ce318262283ea4692",
    "formal_a4_calibration_plan_gate_v4.py": "4c17ff220d956d92cb0b9d223c892db2f1a4da0ca278c0152b4427c86322dfd1",
    "formal_a4_calibration_plan_gate_v6.py": "cf8a143c002eb2a04f35f28355261721d32319379b1c014d78cdbcfc0f5ae7df",
    "formal_codec_train_v2.py": "469821f8962b35593c2ad22964c90c12eec63401ba9720611b6ae42c2b202a26",
    "formal_data_boundary_v3.py": "4eface625cdbb3c60c8f13b547d284a949466b44cb7203d4d54af14e2849a79b",
    "formal_data_boundary_v5.py": "89d25b391c4e0634b760de7082310be54e1d925c0d7d3ef09ac297bc594641e0",
    "formal_data_extract_v3.py": "7a41a1c446f818127c7c20b9a6fe83c6f4900c75348259ea2f826ca55dee9161",
    "formal_data_extract_v5.py": "32895ddfeed253cc9c068f03d71714968e9031f832a94f3bbabee506669a4a44",
    "formal_data_load_v3.py": "a6707e4d0f6523b18b621093c84cbd8827152521907a03fab778585108d7c9b6",
    "formal_data_load_v5.py": "877b4c522a8be2d63debd372679d9335908b46189fcb71d5e268fe988d4f18ac",
    "formal_data_store_v5.py": "d5849640460a53869247fc2ed77a653be243f38dad3f798deffc0b41fa1a888b",
    "formal_data_supervisor_v3.py": "f972d69b473c691cf9e07fce0d0333e3d37518e8ae646a4d1ea3388e76caef02",
    "formal_native_model_v2.py": "ae541f24b68ecb8f57725f0ef4675cc506f43963666daa3ba3a02e824ef63aa6",
    "formal_nuplan_processor_v3.py": "45e1313b633de98ec03dd15c717a72dd25092aa5ade3e395e6d15fd3ece7ae7c",
    "formal_nuplan_source_v3.py": "8816703783f71b24a0090f2ad86beda2a143b936c48a5cb3d445c1e54464061c",
    "formal_nuplan_sql_v3.py": "bb13778aaa9db8cdfbe106e7bbcb7b65023fa5537895656c7abb084a745a4d03",
    "formal_s6_train_v2.py": "3304eaa9a2bc288d0ab59007eddde99a5071ea81ab1854b98483f5842bd767b4",
    "formal_time_grid_v3.py": "78de0e5268c3d56edaefaddbb163531ef350104d6c20fc8442b3c77afafa2538",
    "formal_native_model_v3.py": "d4a9a698b47579351f9ebff35047c9403ff5e6cbaa4a05a8e1b020d6a0a60cff",
    "formal_prefix_artifacts_v3.py": "0f2e40051f71eae2c5ed37d51bc8ecc466777627db054076910f6697f0e0eadb",
    "formal_native_model_v4.py": "e8b1650681a159e7e76404d704808ab67d386b4a9af0273980a30c871b49a9f5",
    "formal_s6_train_v6.py": "ad201622a9b3ddc80cde93352b66191831f4dd92865e4f26995eb4ceddf0d922",
    "formal_s6_diag_record_v1.py": "b95c1e3e701544c5392f65098b31f90a68f9dd1e83974afcf3196256f283f457",
    # decision 4: the 241 copy (RERUN_V1_241/a4_action_wire_v3.py), imported by plan gate v6 on 241
    "a4_action_wire_v3.py": "b1286507434dc46c9123d1c8fa8519ca4c831f65e8c10329627b188ff56207fa",
    # package 1 round 2, frozen 2026-11-14 from the files sent to the round-2 review (u_approval_check_v2 is re-frozen
    # once compute_u_v4 is frozen: only its COMPUTE_U_V4_SHA256 constant changes)
    "failure_kind_v1.py": "16a63b0fcb1a068b511104c153104ca4e68d817f1466c125b3ee3bba8a53511c",
    "formal_s6_train_v8.py": "a40d3c82272cf27aea607c0bba56fb777da2ecf8500803dca401e7319eb17e32",
    "formal_training_boundary_v17.py": "f592e7b4f185dbce2c2a3e7922e2ed297302ace3ccda0a1827655bfc8b1a044f",
    "formal_training_run_v17.py": "dc5048d214c54ea680c85f55f33ff22f6655df4f3d53d2a54b908acef0dd40f4",
    "formal_eng_coverage_run_v3.py": "add8386d4e3976ebeade48855625d028a70342bad0517f533e9368bbab64a71d",
    "u_approval_check_v2.py": "2a8701cd5760574d3398b0843b9fb4d29a287263f30278ee21bde7cf6bd9b11a",
    "e_roster_v1.py": "dc6f6b585f2b35765ef2b96a6a248f8b38dedf7933fa999b24fde771901782a3",
    "e_roster_v2.py": "c9cc23d1f4c35d47bc554d4c66e6f91b8a1b15ce0342928c5857f3666c27af49",
    "e_attempt_schema_v1.py": "e4515a419048df6065f6743ec714325a2b8ed953f42f8939612d80a295f42e01",
    "e_attempt_schema_v2.py": "6dadb6913bfeef71e4348958bc6595cc02ec589cff87ac99f0ed65298ecba64e",
    "lock_q_grid_v3.py": "ddc8fc5cd0fb967bf6f90a5b9a9a0a864cbf6c78a40c9f52d42184a05612c461",
    "eng_gates_v3.py": "12808ba197b1e3fcc64a83134822c02e2261ff66b1606140431458c53f6d7d1e",
    "formal_enf_eval_v1.py": "7b1131488213804a7bffad99753f9da1b2f3dddacd41ecc329f19916456ae2f2",
    "enf_count_v1.py": "3691e890435ce8eeda3df8bd76d7dd0752ae79bb2bed0ed0b88895bf35eac694",
    "stabilization_artifacts_v8.py": "bbc85e7e988ef51e20d47f883b87f2f36ca4c81b1954ef97df85c9640c1e62ac",
}
CODEC_TRAINING = {
    "formal_training_boundary_v5.py": "56ebbcddb353c56832e9e4b1899fc2e42305b8062a50facb43a31bd1fa160028",
    "formal_training_run_v5.py": "196c816659020e2448f5a576e0d38e0c4a393c7ee8949f746dbb6953c2cde270",
    "formal_native_model_v2.py": "ae541f24b68ecb8f57725f0ef4675cc506f43963666daa3ba3a02e824ef63aa6",
    "formal_codec_train_v2.py": "469821f8962b35593c2ad22964c90c12eec63401ba9720611b6ae42c2b202a26",
    "formal_s6_train_v2.py": "3304eaa9a2bc288d0ab59007eddde99a5071ea81ab1854b98483f5842bd767b4"
}
SPEC_SCHEMA = "skillformer_stage2_batch_v3"
STATE_SCHEMA = "skillformer_stage2_batch_state_v3"
RESULT_SCHEMA = "skillformer_stage2_batch_result_v3"
CONTINUATION_SCHEMA = "skillformer_e_continuation_v1"
STAGE = "stage2_batch"
PURPOSE_E, PURPOSE_UCAL = "engineering_coverage_E", "u_calibration_2h"
PURPOSE_ENF = "enf_readonly_eval"  # v21
PURPOSES = (PURPOSE_E, PURPOSE_ENF)  # the calibration purpose stays with stage v19
PLAN_SCHEMA_OF = {PURPOSE_E: "skillformer_e_plan_v3", PURPOSE_ENF: "skillformer_e_plan_v3"}
TWO_LANE_SEGMENTS = ("Q2a", "Q2b")
MAX_RUNS = 23
SPEC_KEYS = frozenset({"schema", "status", "stage", "purpose", "not_confirmatory", "module_sha256", "module_root",
                       "runs", "plan", "predecessor", "shared", "max_parallel", "poll_seconds", "max_admissions",
                       "per_task_user_execution_authorized", "batch_output_dir", "continuation"})
CONTINUATION_KEYS = frozenset({"schema", "plan_sha256", "segment", "histories", "rulings"})
FAILURE_STATUSES = ("NUMERIC_FAILURE", "OTHER_FAILURE")
NEVER_STARTED = ("NOT_STARTED_GPU", "NOT_STARTED_DEADLINE", "NOT_STARTED_PAUSED")  # == e_attempt_schema_v1
SCHEDULER_TERMINAL = ("CHILD_EXIT0",) + FAILURE_STATUSES + ("TERMINATED_AT_BATCH_DEADLINE",) + NEVER_STARTED
NOT_STARTED_CAUSES = ("GPU", "DEADLINE", "PAUSED", "SPAWN_LATE", "CLOCK_INCONSISTENT")
SHARED_KEYS = {"freeze", "parents", "contract", "preregistration", "old_assets"}
RUN_KEYS = {"run_id", "policy", "request", "output_dir"}
PREDECESSOR_KEYS = {"codec_plan", "codec_completion", "codec_producer_request"}
GPU_INSUFFICIENT = "INSUFFICIENT_GPU_MEMORY_DO_NOT_START"
SPAWN_LATE = "SPAWN_LATE_REFUSED_BEFORE_TRAINING"
STATE, RESULT = "batch_state.json", "batch_result.json"
STATE_CAP = 8 << 20
CHILD_GRACE = 120.0
OVERDUE_GRACE, DEADLINE_GRACE = 10.0, 5.0  # the supervisor allows the scheduler 20 s past its deadline
CHILD_LOG_CAP = (1 << 20) - 256  # per stream and admission, written at most; leaves room for the truncation note
LOG_JOIN_SECONDS = 2.0
GUARD_MARGIN = 660  # v17r: scheduler threshold, the 600 s entry margin plus 60 s for the clock domains
ENTRY_MARGIN = 600  # v17r: run-one entry check
SPAWN_LIMIT = 60  # v17r: run-one must start within 60 s (monotonic) of the admission stamp
CLOCK_TOLERANCE = 1.0  # v17r: UTC and monotonic remainders to the supervised deadline agree within 1 s
MAX_ADMISSIONS = 5
READMIT_STATUS = {3: "PENDING_READMISSION_GPU_REFUSED_BEFORE_TRAINING", 5: "PENDING_READMISSION_SPAWN_LATE"}
EXHAUSTED = {3: ("NOT_STARTED_GPU", "GPU"), 5: ("NOT_STARTED_DEADLINE", "SPAWN_LATE")}


class GpuRefused(ValueError):
    def __init__(self, observation):
        super().__init__(GPU_INSUFFICIENT)
        self.observation = observation


class SpawnLate(ValueError):
    def __init__(self, record):
        super().__init__(SPAWN_LATE)
        self.record = record


def require(ok, message):
    if not ok:
        raise ValueError(message)


def pin(item, cap=8 << 20):
    require(isinstance(item, dict) and set(item) == {"path", "sha256"}, "A4 pin fields differ")
    path = Path(item["path"])
    require(path.is_absolute() and path.resolve() == path and path.is_file(), "A4 pin path differs")
    require(0 < path.stat().st_size <= cap, "A4 pin size differs: " + path.name)
    with path.open("rb") as stream:
        raw = stream.read(cap + 1)
    require(0 < len(raw) <= cap and hashlib.sha256(raw).hexdigest() == item["sha256"],
            "A4 pin SHA/size differs: " + path.name)
    return raw


def atomic_json(path, value):
    raw = (json.dumps(value, sort_keys=True, indent=1) + "\n").encode("utf-8")
    pending = path.with_name(path.name + ".pending")
    with pending.open("wb") as stream:
        stream.write(raw)
        stream.flush()
        os.fsync(stream.fileno())
    os.replace(pending, path)


def _is_hex64(value):
    return isinstance(value, str) and len(value) == 64 and all(c in "0123456789abcdef" for c in value)


def load_closure(spec):
    require(isinstance(spec, dict) and set(spec) == SPEC_KEYS, "step-2 batch spec keys differ")
    require(spec.get("status") == "READY_FOR_SEPARATE_USER_APPROVAL" and spec.get("schema") == SPEC_SCHEMA
            and spec.get("stage") == STAGE and spec.get("not_confirmatory") is True
            and spec.get("purpose") in PURPOSES, "step-2 batch identity differs")
    require(spec["module_sha256"] == REVIEWED and all(_is_hex64(v) for v in REVIEWED.values()),
            "reviewed step-2 closure differs or is not frozen")
    root = Path(spec["module_root"])
    require(root.is_absolute() and root.resolve() == root, "module root differs")
    for name, expected in REVIEWED.items():
        pin({"path": str(root / name), "sha256": expected})
    if str(root) not in sys.path:
        sys.path.insert(0, str(root))


def codec_training_compatible(provenance_codes, producer, consumer):
    from formal_training_boundary_v17 import TRAINING_FILES
    return (provenance_codes == producer["training_code_sha256"] == CODEC_TRAINING
            and consumer["training_code_sha256"] == {name: REVIEWED[name] for name in TRAINING_FILES})


def check_codec(scope, plan, inputs, validated):
    """The v16/v18 codec-1 reference check (metadata and bytes, no deserialization), bound to boundary v17."""
    from formal_a4_calibration_plan_gate_v6 import OLD_PREREG_SHA, PREREG_SHA
    completion, producer = validated["predecessor"]
    request, hashes = scope["request"], scope["hashes"]
    entry = request["codec"]
    require(inputs["codec_completion"] == {"path": entry["completion_path"], "sha256": entry["completion_sha256"]}
            and Path(entry["completion_path"]).name == "completion.json"
            and completion["attempt_id"] == entry["producer_attempt_id"]
            and completion["request_sha256"] == entry["producer_request_sha256"]
            and completion["freeze_sha256"] == hashes["freeze"]
            and completion["provenance_sha256"] == entry["provenance_sha256"]
            and completion["checkpoint_sha256"] == entry["sha256"] == plan["predecessor"]["codec_checkpoint_sha256"],
            "same completed codec-1 reference required")
    require(entry["sha256"] not in scope["old_sha256"], "historical codec is forbidden")
    remaining = min(producer["limits"]["output_bytes"], 32 << 20) - len(pin(inputs["codec_completion"]))
    provenance_raw = pin({"path": entry["provenance_path"], "sha256": entry["provenance_sha256"]}, remaining)
    provenance = json.loads(provenance_raw)
    require(provenance.get("schema") == "skillformer_training_provenance_v3"
            and provenance.get("status") == "PENDING_PARENT_ACCEPTANCE"
            and provenance.get("authorization_key") == "calibration_pilot"
            and all(provenance.get(key) == completion[key] for key in
                    ("attempt_id", "request_sha256", "contract_id", "freeze_sha256", "checkpoint_sha256"))
            and provenance["input_control_sha256"]["preregistration"] == OLD_PREREG_SHA
            and producer["preregistration_sha256"] == OLD_PREREG_SHA
            and hashes["preregistration"] == PREREG_SHA, "codec-1 provenance/controls differ")
    expected_data = {role: {kind: item["sha256"] for kind, item in parts.items()}
                     for role, parts in request["data_artifacts"].items()}
    result = provenance["result"]
    require(provenance["data_sha256"] == expected_data
            and codec_training_compatible(provenance["code_sha256"], producer, request)
            and provenance["R03_code_sha256"] == producer["code_sha256"] == request["code_sha256"]
            and provenance["model_sources"] == producer["model_sources"]
            and {k: v["sha256"] for k, v in producer["model_sources"].items()}
            == {k: v["sha256"] for k, v in request["model_sources"].items()}
            and provenance["training_request"] == producer["training"]
            and result["codec_id"] == "codec-1" and result["seed"] == 1 and result["epochs"] == 400
            and result["training_role"] == result["normalization_role"] == "D0"
            and result["selection_role"] == "V0", "codec-1 data/code/training provenance differs")
    pin({"path": entry["path"], "sha256": entry["sha256"]}, remaining - len(provenance_raw))


def run_scope_enf(spec, index):
    """v21: gate the single E-nf run through formal_enf_eval_v1.enf_gate (no training block, no codec-1 check)."""
    from formal_a4_calibration_plan_gate_v6 import PREREG_SHA
    from formal_enf_eval_v1 import enf_gate
    from formal_training_boundary_v17 import read_training_controls
    runs = spec["runs"]
    require(isinstance(runs, list) and len(runs) == 1 and index == 0, "an E-nf batch holds exactly one run")
    entry = runs[0]
    require(isinstance(entry, dict) and set(entry) == RUN_KEYS and entry["run_id"] == "enf", "E-nf run entry differs")
    require(isinstance(spec["shared"], dict) and set(spec["shared"]) == SHARED_KEYS, "shared control fields differ")
    controls = dict(spec["shared"], policy=entry["policy"], request=entry["request"])
    entries = {name: (Path(item["path"]), item["sha256"]) for name, item in controls.items()}
    extra = {name: entries.pop(name) for name in ("preregistration", "old_assets")}
    data, hashes = read_training_controls(entries, extra)
    require(hashes["preregistration"] == PREREG_SHA, "preregistration differs")
    scope = enf_gate(data, hashes, Path(entry["output_dir"]))
    require(scope["request"]["attempt_id"].endswith("enf") and scope["request"]["device"] == "cuda:0",
            "E-nf run identity or device differs")
    require(spec["predecessor"] is None and spec["plan"] == scope["request"]["e_plan"],
            "an E-nf spec pins the request's E plan and no codec predecessor")
    return scope, entry


def check_batch_enf(spec):
    """v21: the E-nf batch: one run "enf", max_parallel 1, no continuation; returns the batch info."""
    runs = spec["runs"]
    require(isinstance(runs, list) and len(runs) == 1 and isinstance(runs[0], dict) and runs[0].get("run_id") == "enf"
            and spec.get("max_parallel") == 1 and spec.get("continuation") is None,
            "an E-nf batch is one run 'enf' at max_parallel 1 without continuation")
    require(type(spec.get("poll_seconds")) is int and 30 <= spec["poll_seconds"] <= 600
            and type(spec.get("max_admissions")) is int and 1 <= spec["max_admissions"] <= MAX_ADMISSIONS,
            "scheduler controls differ")
    batch_out = Path(spec["batch_output_dir"])
    require(batch_out.is_absolute(), "batch output directory must be absolute")
    scope, entry = run_scope_enf(spec, 0)
    output = Path(entry["output_dir"])
    require(output.name == "training" and output.parent.name == "enf"
            and batch_out not in output.parents and output not in batch_out.parents,
            "the E-nf output directory must be <run root>/enf/training, apart from the batch directory")
    request, auth = scope["request"], scope["auth"]
    expiry = datetime.fromisoformat(auth["expires_at"])
    require(expiry.tzinfo is not None, "authorization expiry carries no timezone")
    identity = {"kind": "enf", "attempt_id": request["attempt_id"], "training": None, "codec": None,
                "preregistration_sha256": scope["hashes"]["preregistration"], "seconds": request["limits"]["seconds"],
                "expires_at": expiry.isoformat(), "recorder": None, "output_dir": str(output),
                "e_identity": {"kind": "enf", "e_plan_sha256": scope["plan_sha256"]}}
    return {"cap": request["limits"]["gpu_memory_cap_mib"], "purpose": PURPOSE_ENF,
            "plan_sha256": scope["plan_sha256"], "segment": "ENF", "q_lock_sha256": scope["lock_sha256"],
            "edet": None, "identities": {"enf": identity}, "continuation_sha256": None}


def run_scope(spec, index):
    """Gate one run of the batch through entry v2; returns (scope, run entry). Never reads arrays or uses the GPU
    (boundary v17's recorder choke point runs inside the gate)."""
    if spec.get("purpose") == PURPOSE_ENF:  # v21
        return run_scope_enf(spec, index)
    from formal_a4_calibration_plan_gate_v6 import PREREG_SHA, validate_plan
    from formal_eng_coverage_run_v3 import eng_gate
    from formal_training_boundary_v17 import read_training_controls
    runs = spec["runs"]
    require(isinstance(runs, list) and type(index) is int and 0 <= index < len(runs), "run index differs")
    entry = runs[index]
    require(isinstance(entry, dict) and set(entry) == RUN_KEYS, "run entry fields differ")
    plan = json.loads(pin(spec["plan"]))
    inputs = spec["predecessor"]
    require(isinstance(inputs, dict) and set(inputs) == PREDECESSOR_KEYS and plan.get("phase") == "native",
            "native phase/predecessor differs")
    validated = validate_plan(plan, {name: pin(item) for name, item in inputs.items()})
    require(isinstance(spec["shared"], dict) and set(spec["shared"]) == SHARED_KEYS, "shared control fields differ")
    controls = dict(spec["shared"], policy=entry["policy"], request=entry["request"])
    entries = {name: (Path(item["path"]), item["sha256"]) for name, item in controls.items()}
    extra = {name: entries.pop(name) for name in ("preregistration", "old_assets")}
    data, hashes = read_training_controls(entries, extra)
    require(hashes["preregistration"] == plan["preregistration_sha256"] == PREREG_SHA, "preregistration differs")
    scope = eng_gate(data, hashes, Path(entry["output_dir"]))
    request = scope["request"]
    require(isinstance(entry["run_id"], str) and request["attempt_id"].endswith(entry["run_id"])
            and request["training"]["device"] == "cuda:0", "run identity or device differs")
    require(scope["e_identity"]["run_id"] == entry["run_id"], "the stage run_id is not its plan row id (e_run_id)")
    if request["training"]["head"] != "raw_waypoint":  # output_only and joint load codec-1
        check_codec(scope, plan, inputs, validated)
    return scope, entry


def _plan_row(scope, plan_cache):
    """(plan_schema, plan_sha256, segment, row, attention) of the run's plan row, from the plan bytes the entry gate
    pinned and validated; one parse per plan."""
    import e_roster_v2 as roster
    identity, request = scope["e_identity"], scope["request"]
    sha = identity["e_plan_sha256"]
    if sha not in plan_cache:
        plan = json.loads(pin(request["e_plan"]))
        if identity["plan_schema"] == roster.PLAN_SCHEMA_E:
            index = {run_id: row for run_id, (_, row) in roster.check_plan_roster(plan, scope["e_approval"]).items()}
            attention = plan["attention"]
        else:
            index = roster.check_calibration_rows(plan["rows"])
            attention = roster.CALIBRATION_ATTENTION
        plan_cache[sha] = (index, attention)
    index, attention = plan_cache[sha]
    return identity["plan_schema"], sha, identity["segment"], index[identity["run_id"]], attention


def check_continuation(spec, info, rows):
    """Decision 8 (consistency only; the local ledger check is authoritative). `rows` maps stage run_id to
    (plan_schema, plan_sha256, segment, row, attention, attempt_id). Returns the record's SHA-256 or None."""
    import e_attempt_schema_v2 as sch
    import eng_gates_v3 as gates
    item = spec["continuation"]
    if item is None:
        return None
    raw = pin(item)
    try:
        record = sch.strict_loads(raw)
    except (ValueError, TypeError) as exc:
        raise ValueError("continuation record is not strict JSON: %s" % exc) from exc
    require(isinstance(record, dict) and set(record) == CONTINUATION_KEYS and record["schema"] == CONTINUATION_SCHEMA,
            "continuation record keys or schema differ")
    require(record["plan_sha256"] == info["plan_sha256"] and record["segment"] == info["segment"],
            "the continuation record names another plan or segment")
    histories, rulings = record["histories"], record["rulings"]
    require(isinstance(histories, dict) and histories and set(histories) <= set(rows),
            "the continuation record lists no history or a row outside this batch")
    require(isinstance(rulings, dict) and set(rulings) <= set(histories), "tier-B rulings name an unlisted row")
    for run_id, history in histories.items():
        plan_schema, plan_sha, segment, row, attention, attempt_id = rows[run_id]
        expected = sch.history_identity(plan_schema, plan_sha, segment, row, attention)
        row_rulings = rulings.get(run_id)
        require(gates.requeue_eligible(history, expected, row_rulings) is True,
                "row %s is not requeue-eligible (a decided row is never re-admitted)" % run_id)
        checked = gates.validate_history(history, expected, row_rulings)
        require(all(attempt["attempt_id"] != attempt_id for attempt in checked["attempts"]),
                "row %s repeats an earlier attempt id" % run_id)
    return hashlib.sha256(raw).hexdigest()


def check_batch(spec):
    """Every run gated before anything starts (finding 2: the batch is checked as a whole, not row by row). Returns
    the batch info: cap, purpose, plan SHA, segment, Q lock SHA, E-det kind, continuation SHA and, per run, what the
    scheduler and the failure classification need (the output directory exists only after admission, so the gate
    cannot run again then)."""
    load_closure(spec)
    if spec["purpose"] == PURPOSE_ENF:  # v21
        return check_batch_enf(spec)
    import e_roster_v2 as roster
    from formal_training_boundary_v17 import RECORDER_BLOCK
    runs = spec["runs"]
    require(isinstance(runs, list) and 1 <= len(runs) <= MAX_RUNS
            and all(isinstance(r, dict) and isinstance(r.get("run_id"), str) for r in runs)
            and len({r["run_id"] for r in runs}) == len(runs), "the batch must hold 1 to 23 distinct runs")
    require(type(spec.get("max_parallel")) is int and spec["max_parallel"] in (1, 2)
            and type(spec.get("poll_seconds")) is int and 30 <= spec["poll_seconds"] <= 600
            and type(spec.get("max_admissions")) is int and 1 <= spec["max_admissions"] <= MAX_ADMISSIONS,
            "scheduler controls differ")
    batch_out = Path(spec["batch_output_dir"])
    require(batch_out.is_absolute(), "batch output directory must be absolute")
    purpose = spec["purpose"]
    identities, rows, plan_cache = {}, {}, {}
    seen = {"cap": set(), "plan": set(), "segment": set(), "lock": set(), "purpose": set()}
    outputs, attempts, roles, pair_flags, lane_pins = set(), set(), [], [], []
    for index in range(len(runs)):
        scope, entry = run_scope(spec, index)
        request, auth, ident = scope["request"], scope["auth"], scope["e_identity"]
        output = Path(entry["output_dir"])
        require(output.name == "training" and output.parent.name == entry["run_id"],
                "the output directory must be <run root>/<run_id>/training")
        require(batch_out not in output.parents and output not in batch_out.parents and output != batch_out,
                "a run output and the batch directory overlap")
        require(scope["recorder"] == RECORDER_BLOCK, "the recorder block differs from RECORDER_BLOCK (finding 4)")
        require(ident["plan_schema"] == PLAN_SCHEMA_OF[purpose] and auth.get("purpose") == purpose,
                "the run's plan kind or authorization purpose differs from the batch purpose")
        flag = auth.get("edet_pair_parallel_authorized", False)
        require(type(flag) is bool, "edet_pair_parallel_authorized must be a bool")
        pair_flags.append(flag)
        lane_pins.append(auth.get("e_two_lane_triple_state_sha256"))
        seen["cap"].add(request["limits"]["gpu_memory_cap_mib"])
        seen["plan"].add(ident["e_plan_sha256"])
        seen["segment"].add(ident["segment"])
        seen["lock"].add(ident["q_lock_sha256"])
        seen["purpose"].add(auth.get("purpose"))
        outputs.add(str(output))
        attempts.add(request["attempt_id"])
        roles.append(ident["role"])
        plan_schema, plan_sha, segment, row, attention = _plan_row(scope, plan_cache)
        rows[entry["run_id"]] = (plan_schema, plan_sha, segment, row, attention, request["attempt_id"])
        expiry = datetime.fromisoformat(auth["expires_at"])
        require(expiry.tzinfo is not None, "authorization expiry carries no timezone")
        seconds = request["limits"]["seconds"]
        identities[entry["run_id"]] = {
            "attempt_id": request["attempt_id"], "training": request["training"],
            "preregistration_sha256": scope["hashes"]["preregistration"], "codec": request.get("codec"),
            "seconds": seconds, "expires_at": expiry.isoformat(), "recorder": dict(scope["recorder"]),
            "e_identity": dict(ident), "output_dir": str(output)}
    require(all(len(values) == 1 for values in seen.values()),
            "runs differ in GPU cap, plan, segment, Q lock or purpose")
    require(len(outputs) == len(attempts) == len(runs), "two runs share an output directory or an attempt id")
    info = {"cap": seen["cap"].pop(), "purpose": purpose, "plan_sha256": seen["plan"].pop(),
            "segment": seen["segment"].pop(), "q_lock_sha256": seen["lock"].pop(), "edet": None,
            "identities": identities}
    if info["segment"] in roster.EDET_SEGMENTS:
        info["edet"] = roster.check_edet_batch(roles, spec["max_parallel"],
                                               pair_parallel_authorized=all(pair_flags))
    else:
        require(not any(role in roster.EDET_ROLES for role in roles), "an E-det role outside an E-det segment")
        require(not any(pair_flags), "edet_pair_parallel_authorized outside the E-det pair batch")
        if spec["max_parallel"] == 2:  # user decision 2026-11-14: two lanes only after an E-det release of 2
            require(info["segment"] in TWO_LANE_SEGMENTS and _is_hex64(lane_pins[0])
                    and all(pin_ == lane_pins[0] for pin_ in lane_pins),
                    "two lanes outside E-det need segment Q2a/Q2b and one pinned COMPLETE_VALID release-2 triple state")
        else:
            require(all(pin_ is None for pin_ in lane_pins), "a two-lane pin on a one-lane batch")
    if purpose == PURPOSE_E:
        roster.check_d6_order([rows[r["run_id"]][3] for r in runs])
    info["continuation_sha256"] = check_continuation(spec, info, rows)
    return info


def bind_scheduler(spec):
    """Design 3 (run-one): the child is bound to its live scheduler. Reads only the batch state, under a cap."""
    path = Path(spec["batch_output_dir"]) / STATE
    require(path.is_file(), "no batch state: run-one runs only as a child of the stage2_batch scheduler")
    with path.open("rb") as stream:
        raw = stream.read(STATE_CAP + 1)
    require(len(raw) <= STATE_CAP, "batch state exceeds its cap")
    state = json.loads(raw)
    require(isinstance(state, dict) and state.get("schema") == STATE_SCHEMA
            and type(state.get("scheduler_pid")) is int and state["scheduler_pid"] == os.getppid()
            and state.get("batch_status") == "RUNNING",
            "run-one is not a child of this batch's running scheduler")


def run_one(spec, index, admission, admitted, supervised_deadline, auth_deadline, expires_at, run_seconds):
    """The single-run path: scheduler binding, v17r entry check, entry v2 gate, startup GPU observation, run v17
    supervise_and_accept."""
    bind_scheduler(spec)
    now_mono = time.monotonic()
    now_utc = datetime.now(timezone.utc)
    expiry = datetime.fromisoformat(expires_at)
    require(expiry.tzinfo is not None, "authorization expiry carries no timezone")
    values = {"elapsed_s": now_mono - admitted, "remaining_supervised_s": supervised_deadline - now_mono,
              "remaining_auth_monotonic_s": auth_deadline - now_mono,
              "remaining_auth_wall_s": (expiry - now_utc).total_seconds()}
    failed = [name for name, ok in (
        ("elapsed", 0 <= values["elapsed_s"] <= SPAWN_LIMIT),
        ("supervised", values["remaining_supervised_s"] >= run_seconds + ENTRY_MARGIN),
        ("auth_monotonic", values["remaining_auth_monotonic_s"] >= run_seconds + ENTRY_MARGIN),
        ("auth_wall", values["remaining_auth_wall_s"] >= run_seconds + ENTRY_MARGIN)) if not ok]
    if failed:
        raise SpawnLate(dict(values, status=SPAWN_LATE, failed_checks=failed, admitted_monotonic=admitted,
                             now_monotonic=now_mono, supervised_deadline_monotonic=supervised_deadline,
                             auth_deadline_monotonic=auth_deadline, auth_expires_at=expires_at,
                             run_seconds=run_seconds, now_utc=now_utc.isoformat(), admission=admission))
    started = now_mono
    load_closure(spec)
    from formal_training_boundary_v17 import check_budget
    from formal_training_run_v17 import GpuCapacityError, observe_gpu, supervise_and_accept
    scope, entry = run_scope(spec, index)
    request = scope["request"]
    require(datetime.fromisoformat(scope["auth"]["expires_at"]) == expiry
            and request["limits"]["seconds"] == run_seconds, "run-one expiry or time cap differs from the scheduler's")
    deadline = min(started + run_seconds, auth_deadline, supervised_deadline)
    check_budget(deadline, scope["auth"]["expires_at"])
    cap = request["limits"]["gpu_memory_cap_mib"]
    evidence_dir = Path(entry["output_dir"]).parent / ("gpu_checks_a%d" % admission)
    evidence_dir.mkdir(parents=False, exist_ok=False)
    try:
        startup = observe_gpu(cap, "startup", evidence_dir)
    except GpuCapacityError as exc:
        raise GpuRefused(exc.observation) from exc
    scope.update(gpu_startup_observation=startup, gpu_evidence_dir=str(evidence_dir),
                 gpu_lock_path=str(Path(spec["batch_output_dir"]) / "gpu_check.lock"))
    check_budget(deadline, scope["auth"]["expires_at"])
    try:
        if spec["purpose"] == PURPOSE_ENF:  # v21
            from formal_enf_eval_v1 import supervise_and_accept_enf
            accepted = supervise_and_accept_enf(scope, deadline)
        else:
            accepted = supervise_and_accept(scope, deadline)
    except (ValueError, RuntimeError) as exc:
        post = evidence_dir / "post_load.json"
        if post.is_file() and not Path(entry["output_dir"]).exists():
            observation = json.loads(post.read_bytes())
            if observation.get("decision") in {"INSUFFICIENT", "UNKNOWN"}:
                raise GpuRefused(observation) from exc
        raise
    checks = {phase: hashlib.sha256((evidence_dir / (phase + ".json")).read_bytes()).hexdigest()
              for phase in ("startup", "post_load")}
    return dict(accepted, gpu_checks_sha256=checks, run_id=entry["run_id"], admission=admission)


def descendants(root_pid):
    """PIDs of root_pid and all its descendants, from /proc (read-only)."""
    children = {}
    for name in os.listdir("/proc"):
        if not name.isdigit():
            continue
        try:
            with open("/proc/%s/stat" % name, "rb") as stream:
                fields = stream.read().rsplit(b")", 1)[1].split()
            children.setdefault(int(fields[1]), []).append(int(name))
        except (OSError, IndexError, ValueError):
            continue
    found, stack = set(), [root_pid]
    while stack:
        pid = stack.pop()
        if pid not in found:
            found.add(pid)
            stack.extend(children.get(pid, []))
    return found


def admission_check(cap, running, margin):
    """VRAM only (coexistence relaxation): free memory minus the not-yet-allocated part of our running runs' caps must
    cover cap + margin. Other users' processes are counted only through the memory they use; none blocks."""
    from formal_training_run_v17 import _gpu_query, _reported_int
    rows, error = _gpu_query("gpu", "--query-gpu=memory.used,memory.total")
    apps, app_error = _gpu_query("compute", "--query-compute-apps=pid,used_memory")
    if error or app_error or rows is None or len(rows) != 1:
        return {"decision": "UNKNOWN", "reason": error or app_error or "gpu_count_not_one"}
    fields = rows[0].split(",")
    used, total = (_reported_int(x, 0, 999999999) for x in fields) if len(fields) == 2 else (None, None)
    if used is None or total is None or used > total:
        return {"decision": "UNKNOWN", "reason": "gpu_output_format"}
    by_pid = {}
    for row in apps or []:
        parts = row.split(",")
        if len(parts) != 2:
            return {"decision": "UNKNOWN", "reason": "compute_output_format"}
        pid, mib = _reported_int(parts[0], 1, 999999999), _reported_int(parts[1], 0, 999999999)
        if pid is None or mib is None:
            return {"decision": "UNKNOWN", "reason": "compute_output_format"}
        by_pid[pid] = by_pid.get(pid, 0) + mib
    reserve = 0
    for child in running.values():
        ours = sum(by_pid.get(pid, 0) for pid in descendants(child["process"].pid))
        reserve += max(0, cap - ours)
    free = total - used
    available = free - reserve
    decision = "ADMIT" if available >= cap + margin else "WAIT"
    return {"decision": decision, "free_mib": free, "reserved_for_running_mib": reserve,
            "required_mib": cap + margin, "running": len(running)}


def child_setup():
    """Own process group inside the watchdog's session (the supervisor's marker census stays valid), lower priority."""
    os.setpgid(0, 0)
    os.nice(10)


def leader_exited(process):
    """True once the child leader has exited; it is observed, not reaped, so its group id stays ours until reaped."""
    return os.waitid(os.P_PID, process.pid, os.WEXITED | os.WNOHANG | os.WNOWAIT) is not None


class BoundedLogs:
    """Copies a child's stdout and stderr to their files, keeping at most CHILD_LOG_CAP bytes each (v18)."""

    def __init__(self, pairs):
        import threading
        self.threads = [threading.Thread(target=self.copy, args=pair, daemon=True) for pair in pairs]
        for thread in self.threads:
            thread.start()

    @staticmethod
    def copy(source, sink):
        kept = dropped = 0
        try:
            descriptor = source.fileno()
            while True:
                chunk = os.read(descriptor, 1 << 16)
                if not chunk:
                    break
                room = max(0, CHILD_LOG_CAP - kept)
                if room:
                    sink.write(chunk[:room])
                    sink.flush()
                    kept += min(room, len(chunk))
                dropped += max(0, len(chunk) - room)
            if dropped:
                sink.write(("\n[log truncated: %d bytes dropped]\n" % dropped).encode("ascii"))
        finally:
            sink.close()
            source.close()

    def join(self, seconds):
        for thread in self.threads:
            thread.join(seconds)


def end_groups(processes, grace):
    """End our own children with everything in their process groups (v18): SIGTERM to every group, observe the
    leaders without reaping until all exited or the shared grace ran out, SIGKILL to every group, reap last."""
    for process in processes:
        try:
            os.killpg(process.pid, signal.SIGTERM)
        except ProcessLookupError:
            pass
    limit = time.monotonic() + grace
    waiting = list(processes)
    while waiting and time.monotonic() < limit:
        waiting = [p for p in waiting if os.waitid(os.P_PID, p.pid, os.WEXITED | os.WNOHANG | os.WNOWAIT) is None]
        if waiting:
            time.sleep(0.2)
    for process in processes:
        try:
            os.killpg(process.pid, signal.SIGKILL)
        except ProcessLookupError:
            pass
    return [process.wait() for process in processes]


def _bounded_read(path, cap):
    """The file's bytes if it is a regular file of at most `cap` bytes; None if it does not exist."""
    if not path.exists():
        return None
    require(path.is_file() and not path.is_symlink(), "failure evidence is not a regular file: " + path.name)
    with path.open("rb") as stream:
        raw = stream.read(cap + 1)
    require(len(raw) <= cap, "failure evidence exceeds its cap: " + path.name)
    return raw


def _file_sha256(path):
    require(path.is_file() and not path.is_symlink(), "product is not a regular file: " + path.name)
    sha = hashlib.sha256()
    with path.open("rb") as stream:
        for chunk in iter(lambda: stream.read(1 << 20), b""):
            sha.update(chunk)
    return sha.hexdigest()


def classify_failure(output_dir, identity):
    """NUMERIC_FAILURE only for failure evidence that artifacts v8 failed_run_evidence ACCEPTS (curve, record, rescale
    log, provenance when present, observed checkpoint.pt SHA, prefix listing; no recorder files here) with class
    NUMERIC; OTHER_FAILURE otherwise. Never raises: unreadable, missing or invalid evidence is OTHER_FAILURE with the
    reason. Retry and OOM tiers are not decided here (eng_gates_v2 on the returned evidence)."""
    if identity.get("kind") == "enf":  # v21: E-nf writes no training artifacts
        return "OTHER_FAILURE", {"record": "ENF", "training_dir_exists": Path(output_dir).exists()}
    out = Path(output_dir)
    try:
        import stabilization_artifacts_v8 as art
        base = out.parent
        caps = ((art.CURVE_PATH, art.CURVE_CAP), (art.FAILURE_PATH, art.FAILURE_RECORD_CAP),
                (art.LOG_PATH, art.FAILURE_LOG_CAP), (art.PROVENANCE_PATH, art.FAILURE_PROVENANCE_CAP))
        returned = {}
        for relative, cap in caps:
            raw = _bounded_read(base / relative, cap)
            if raw is not None:
                returned[relative] = raw
        if art.FAILURE_PATH not in returned:
            return "OTHER_FAILURE", {"record": "MISSING", "training_dir_exists": out.exists()}
        prefix = out / "prefix"
        names = sorted(item.name for item in prefix.iterdir()) if prefix.is_dir() else None
        checkpoint = out / "checkpoint.pt"
        observed = _file_sha256(checkpoint) if checkpoint.exists() else None
        result = art.failed_run_evidence(returned, identity["training"], identity["preregistration_sha256"],
                                         identity["attempt_id"], identity["codec"], with_recorder=False,
                                         checkpoint=observed, prefix_names=names)
    except Exception as exc:  # noqa: BLE001 - any doubt about the evidence makes the failure OTHER
        return "OTHER_FAILURE", {"record": "INVALID", "error": (str(exc) or type(exc).__name__)[:300]}
    if result["status"] != "ACCEPTED":
        return "OTHER_FAILURE", {"record": "INVALID", "error": (result["reason"] or "")[:300],
                                 "latched_incomplete": result["latched_incomplete"]}
    record = result["summary"]["failure_record"]
    failure = result["failure"]
    status = "NUMERIC_FAILURE" if failure["failure_class"] == "NUMERIC" else "OTHER_FAILURE"
    return status, {"record": "VALID", "failure_class": failure["failure_class"],
                    "failure_kind": failure["failure_kind"], "phase": record["phase"],
                    "last_completed_update": record["last_completed_update"], "record_sha256": failure["record_sha256"],
                    "retry_evidence": result["retry_evidence"], "memory_like": result["memory_like"]}


def sample():
    """One paired clock sample, read back to back (v17r)."""
    return time.monotonic(), datetime.now(timezone.utc)


def evaluate_guard(stamp, d_mono, d_utc, expiry, seconds):
    """v17r: all four admission conditions on one sample; a clock mismatch takes precedence over every deadline."""
    mono, utc = stamp
    remaining_mono = d_mono - mono
    remaining_utc = (d_utc - utc).total_seconds()
    remaining_auth = (expiry - utc).total_seconds()
    required = seconds + GUARD_MARGIN
    checks = {"clock": abs(remaining_utc - remaining_mono) <= CLOCK_TOLERANCE,
              "supervised_mono": remaining_mono >= required, "supervised_utc": remaining_utc >= required,
              "auth": remaining_auth >= required}
    outcome = "CLOCK_STOP" if not checks["clock"] else ("PASS" if all(checks.values()) else "DEADLINE")
    return {"outcome": outcome, "failed": sorted(k for k, ok in checks.items() if not ok),
            "sampled_monotonic": mono, "sampled_at_utc": utc.isoformat(),
            "supervised_deadline_monotonic": d_mono, "supervised_deadline_utc": d_utc.isoformat(),
            "auth_expires_at": expiry.isoformat(), "remaining_supervised_s": remaining_mono,
            "remaining_supervised_utc_s": remaining_utc, "remaining_auth_s": remaining_auth, "required_s": required}


def check_terminal(state, runs):
    """Design 3(iv): the result is written only for a closed, consistent end state."""
    pause = state["pause"]
    for run in runs:
        row = state["runs"][run["run_id"]]
        status = row["status"]
        require(status in SCHEDULER_TERMINAL, "row %s ends in a non-terminal status %s" % (run["run_id"], status))
        if status in NEVER_STARTED:
            require(row["not_started_cause"] in NOT_STARTED_CAUSES, "a never-started row carries no cause")
            require(all(item.get("exit_code") in (3, 5) for item in row["admissions"])
                    and not Path(run["output_dir"]).exists(),
                    "a never-started row has a training directory or a non-refusal admission")
        else:
            require(row["not_started_cause"] is None and row["admissions"], "a started row lacks an admission")
        if status == "NOT_STARTED_PAUSED":
            require(pause is not None and row["not_started_cause"] == "PAUSED", "NOT_STARTED_PAUSED without a pause")
    if pause is not None:
        require(state["runs"][pause["run_id"]]["status"] == pause["status"] in FAILURE_STATUSES,
                "the pause does not name a failed row")


def schedule(spec, spec_path, spec_sha, d_mono, d_utc, out):
    """The batch scheduler. Returns the batch result dict (also written to batch_result.json)."""
    info = check_batch(spec)  # first: it checks the closure and puts the bundle on sys.path (-I leaves it off)
    from formal_training_run_v17 import GPU_MARGIN_MIB
    cap, identities = info["cap"], info["identities"]
    runs = spec["runs"]
    out.mkdir(parents=False, exist_ok=False)  # created only after every run passed its gate; never reused
    state = {"schema": STATE_SCHEMA, "started_at_utc": datetime.now(timezone.utc).isoformat(),
             "scheduler_pid": os.getpid(), "supervised_deadline_monotonic": d_mono,
             "supervised_deadline_utc": d_utc.isoformat(),
             "batch": {key: info[key] for key in ("purpose", "plan_sha256", "segment", "q_lock_sha256", "edet",
                                                  "continuation_sha256")},
             "runs": {r["run_id"]: {"status": "PENDING", "admissions": [], "exit_code": None,
                                    "not_started_cause": None, "attempt_id": identities[r["run_id"]]["attempt_id"],
                                    "seconds": identities[r["run_id"]]["seconds"],
                                    "auth_expires_at": identities[r["run_id"]]["expires_at"],
                                    "recorder": identities[r["run_id"]]["recorder"]} for r in runs},
             "admission_log": [], "batch_status": "RUNNING", "pause": None, "stop_sample": None}
    pending = list(range(len(runs)))
    running = {}
    atomic_json(out / STATE, state)

    def never_started(indices, status, cause):
        for queued in indices:
            row = state["runs"][runs[queued]["run_id"]]
            row["status"], row["not_started_cause"] = status, cause

    def guard_stop(guard):
        clock = guard["outcome"] == "CLOCK_STOP"
        never_started(pending, "NOT_STARTED_DEADLINE", "CLOCK_INCONSISTENT" if clock else "DEADLINE")
        if state["stop_sample"] is None:
            state["stop_sample"] = guard
        atomic_json(out / STATE, state)

    while pending or running:
        now = time.monotonic()
        done = [(index, child, leader_exited(child["process"])) for index, child in sorted(running.items())]
        done = [(index, child, exited) for index, child, exited in done if exited or now > child["deadline"]]
        codes = []
        if done:  # finished or overdue: end each one's whole group (ours only), one shared grace, then reap
            overdue = any(not exited for _, _, exited in done)
            codes = end_groups([child["process"] for _, child, _ in done], OVERDUE_GRACE if overdue else 0.0)
            for _, child, _ in done:
                child["logs"].join(LOG_JOIN_SECONDS)
        for (index, child, exited), code in zip(done, codes):
            run_id = runs[index]["run_id"]
            row = state["runs"][run_id]
            row["exit_code"] = code
            row["admissions"][-1].update(exit_code=code, finished_at_utc=datetime.now(timezone.utc).isoformat(),
                                         finished_monotonic=time.monotonic(), overdue_terminated=not exited)
            del running[index]
            output = Path(runs[index]["output_dir"])
            paused = state["pause"] is not None
            if code in (3, 5) and not output.exists() and exited:
                if paused:
                    row["status"], row["not_started_cause"] = "NOT_STARTED_PAUSED", "PAUSED"
                elif len(row["admissions"]) < spec["max_admissions"]:
                    row["status"] = READMIT_STATUS[code]
                    pending.insert(0, index)
                else:
                    row["status"], row["not_started_cause"] = EXHAUSTED[code]
            elif code == 0 and exited:
                row["status"] = "CHILD_EXIT0"
            else:  # a verified failure class; the first one pauses the batch
                row["status"], row["failure_evidence"] = classify_failure(output, identities[run_id])
                if not paused:
                    state["pause"] = {"run_id": run_id, "status": row["status"],
                                      "at_utc": datetime.now(timezone.utc).isoformat()}
                    never_started(pending, "NOT_STARTED_PAUSED", "PAUSED")
                    pending = []
            atomic_json(out / STATE, state)
        if not pending and not running:
            break
        if pending and len(running) < spec["max_parallel"]:
            ident = identities[runs[pending[0]]["run_id"]]
            expiry, seconds = datetime.fromisoformat(ident["expires_at"]), ident["seconds"]
            guard = evaluate_guard(sample(), d_mono, d_utc, expiry, seconds)
            if guard["outcome"] != "PASS":
                guard_stop(guard)
                pending = []
                continue
            check = admission_check(cap, running, GPU_MARGIN_MIB)
            state["admission_log"].append(dict(check, at_utc=datetime.now(timezone.utc).isoformat()))
            state["admission_log"] = state["admission_log"][-500:]
            if check["decision"] == "ADMIT":
                stamp = sample()  # the admission's own sample: guard, child deadline and the child's lateness use it
                guard = evaluate_guard(stamp, d_mono, d_utc, expiry, seconds)
                if guard["outcome"] != "PASS":
                    guard_stop(guard)
                    pending = []
                    continue
                index = pending.pop(0)
                run_id = runs[index]["run_id"]
                row = state["runs"][run_id]
                auth_mono = stamp[0] + (expiry - stamp[1]).total_seconds()
                admission = len(row["admissions"]) + 1
                log_dir = Path(runs[index]["output_dir"]).parent
                log_dir.mkdir(parents=True, exist_ok=True)
                sinks = [open(log_dir / ("child_a%d_%s.bin" % (admission, name)), "xb") for name in ("stdout", "stderr")]
                env = dict(os.environ, OMP_NUM_THREADS="4", MKL_NUM_THREADS="4")
                process = subprocess.Popen(
                    [sys.executable, "-I", "-B", str(Path(__file__).resolve()), "run-one", "--spec", str(spec_path),
                     "--spec-sha256", spec_sha, "--index", str(index), "--admission", str(admission),
                     "--admitted-monotonic", repr(stamp[0]), "--supervised-deadline-monotonic", repr(d_mono),
                     "--auth-deadline-monotonic", repr(auth_mono), "--auth-expires-at", expiry.isoformat(),
                     "--run-seconds", repr(seconds)],
                    stdin=subprocess.DEVNULL, stdout=subprocess.PIPE, stderr=subprocess.PIPE, env=env,
                    preexec_fn=child_setup)
                running[index] = {"process": process, "deadline": stamp[0] + SPAWN_LIMIT + seconds + CHILD_GRACE,
                                  "logs": BoundedLogs([(process.stdout, sinks[0]), (process.stderr, sinks[1])])}
                row["status"] = "RUNNING"
                row["admissions"].append({"admission": admission, "pid": process.pid,
                                          "started_at_utc": stamp[1].isoformat(), "started_monotonic": stamp[0],
                                          "check": check, "overdue_terminated": False,
                                          "guard": dict(guard, auth_deadline_monotonic=auth_mono)})
                atomic_json(out / STATE, state)
                continue
        if time.monotonic() >= d_mono:
            break
        time.sleep(min(spec["poll_seconds"] if pending and len(running) < spec["max_parallel"] else 5.0,
                       max(0.0, d_mono - time.monotonic())))
    remaining = list(running.items())  # batch deadline: end our own remaining children, all at once
    codes = end_groups([child["process"] for _, child in remaining], DEADLINE_GRACE)
    for _, child in remaining:
        child["logs"].join(LOG_JOIN_SECONDS)
    for (index, _), code in zip(remaining, codes):
        row = state["runs"][runs[index]["run_id"]]
        row.update(status="TERMINATED_AT_BATCH_DEADLINE", exit_code=code)
        row["admissions"][-1].update(exit_code=code, finished_at_utc=datetime.now(timezone.utc).isoformat(),
                                     finished_monotonic=time.monotonic(), overdue_terminated=False)
    if pending:  # design 3(iii): nothing stays pending
        if state["pause"] is not None:
            never_started(pending, "NOT_STARTED_PAUSED", "PAUSED")
        else:
            never_started(pending, "NOT_STARTED_DEADLINE", "DEADLINE")
        pending = []
    state["batch_status"] = "PAUSED_AFTER_FAILURE" if state["pause"] is not None else "ALL_RUNS_ENDED"
    state["not_started"] = sorted(run_id for run_id, row in state["runs"].items() if row["status"] in NEVER_STARTED)
    atomic_json(out / STATE, state)
    check_terminal(state, runs)  # a violation raises: exit 2, no result file
    result = dict(state, schema=RESULT_SCHEMA, finished_at_utc=datetime.now(timezone.utc).isoformat(),
                  gpu_memory_cap_mib=cap)
    atomic_json(out / RESULT, result)
    return result


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("mode", choices=("batch", "run-one"))
    parser.add_argument("--spec", required=True)
    parser.add_argument("--spec-sha256", required=True)
    parser.add_argument("--preflight-only", action="store_true")
    parser.add_argument("--supervised-deadline", type=float)
    parser.add_argument("--supervised-deadline-utc")
    parser.add_argument("--index", type=int)
    parser.add_argument("--admission", type=int)
    parser.add_argument("--admitted-monotonic", type=float)
    parser.add_argument("--supervised-deadline-monotonic", type=float)
    parser.add_argument("--auth-deadline-monotonic", type=float)
    parser.add_argument("--auth-expires-at")
    parser.add_argument("--run-seconds", type=float)
    args = parser.parse_args(argv)
    try:
        spec = json.loads(pin({"path": args.spec, "sha256": args.spec_sha256}))
        if args.mode == "batch":
            if args.preflight_only:
                info = check_batch(spec)
                result = {"status": "STAGE2_BATCH_PREFLIGHT_ONLY_NO_EXECUTION", "arrays_read": False,
                          "gpu_used": False, "segment": info["segment"], "purpose": info["purpose"],
                          "runs": len(spec["runs"])}
            else:
                require(spec["per_task_user_execution_authorized"] is True, "batch execution not separately approved")
                require(args.supervised_deadline is not None and math.isfinite(args.supervised_deadline)
                        and args.supervised_deadline_utc is not None, "both supervisor deadlines required")
                d_utc = datetime.fromisoformat(args.supervised_deadline_utc)
                require(d_utc.tzinfo is not None, "UTC deadline must carry a timezone")
                out = Path(spec["batch_output_dir"])
                require(out.is_absolute() and out.parent.is_dir() and not out.exists(),
                        "batch output directory differs")
                result = schedule(spec, Path(args.spec), args.spec_sha256, args.supervised_deadline, d_utc, out)
                result = {"status": "BATCH_SCHEDULER_COMPLETE", "batch_status": result["batch_status"],
                          "runs": {k: v["status"] for k, v in result["runs"].items()}}
        else:
            require(spec["per_task_user_execution_authorized"] is True, "batch execution not separately approved")
            values = (args.admitted_monotonic, args.supervised_deadline_monotonic, args.auth_deadline_monotonic)
            require(type(args.index) is int and type(args.admission) is int
                    and 1 <= args.admission <= min(MAX_ADMISSIONS, spec["max_admissions"])
                    and all(v is not None and math.isfinite(v) for v in values) and args.auth_expires_at
                    and args.run_seconds is not None and math.isfinite(args.run_seconds) and args.run_seconds > 0,
                    "run-one arguments differ")
            result = run_one(spec, args.index, args.admission, *values, args.auth_expires_at, args.run_seconds)
    except SpawnLate as exc:
        print(json.dumps(exc.record, sort_keys=True))
        return 5
    except GpuRefused as exc:
        observation = exc.observation
        print(json.dumps({"status": GPU_INSUFFICIENT, "phase": observation["phase"],
                          "retry": False, "observation": observation}, sort_keys=True))
        return 3
    except (OSError, ValueError, KeyError, TypeError, ImportError, RuntimeError, subprocess.SubprocessError) as exc:
        print(str(exc), file=sys.stderr)
        return 2
    print(json.dumps(result, sort_keys=True))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
