SPEC_SCHEMA = "skillformer_a4_diag_rerun_v1"
STATE_SCHEMA = "skillformer_a4_diag_rerun_state_v1"
RESULT_SCHEMA = "skillformer_a4_diag_rerun_result_v1"
STAGE = "diag_rerun"
SHARED_KEYS = {"freeze", "parents", "contract", "preregistration", "old_assets"}
RUN_KEYS = {"run_id", "policy", "request", "output_dir"}
PREDECESSOR_KEYS = {"codec_plan", "codec_completion", "codec_producer_request"}
GPU_INSUFFICIENT = "INSUFFICIENT_GPU_MEMORY_DO_NOT_START"
SPAWN_LATE = "SPAWN_LATE_REFUSED_BEFORE_TRAINING"
STATE, RESULT = "batch_state.json", "batch_result.json"
CHILD_GRACE = 120.0
OVERDUE_GRACE, DEADLINE_GRACE = 10.0, 5.0  # the supervisor allows the scheduler 20 s past its deadline
CHILD_LOG_CAP = (1 << 20) - 256  # per stream and admission, written at most; leaves room for the truncation note
LOG_JOIN_SECONDS = 2.0
RERUN_SECONDS = 57600  # amendment §3.2: exactly 16 h for every extra attempt
GUARD_MARGIN = 660  # scheduler threshold: the 600 s of amendment §2.C plus 60 s for the clock domains
ENTRY_MARGIN = 600  # run-one entry check: amendment §2.C's 600 s
SPAWN_LIMIT = 60  # run-one must start within 60 s (monotonic) of the admission stamp
CLOCK_TOLERANCE = 1.0  # UTC and monotonic remainders to the supervised deadline must agree within 1 s
MAX_PARALLEL, POLL_SECONDS, MAX_ADMISSIONS = 1, 60, 5
LQ_RUN_IDS = tuple("%s%s%d" % (v, h, s) for v in ("l", "q") for h in ("raw", "out") for s in (1001, 1002, 1003))
LQ_GRID = {r: ({"l": "L", "q": "Q"}[r[0]], "raw_waypoint" if r[1:4] == "raw" else "output_only_frozen_D", int(r[4:]))
           for r in LQ_RUN_IDS}
READMIT_STATUS = {3: "PENDING_READMISSION_GPU_REFUSED_BEFORE_TRAINING", 5: "PENDING_READMISSION_SPAWN_LATE"}
EXHAUSTED_STATUS = {3: "NOT_STARTED_GPU", 5: "NOT_STARTED_SPAWN_LATE"}


class GpuRefused(ValueError):
    def __init__(self, observation):
        super().__init__(GPU_INSUFFICIENT)
        self.observation = observation


class SpawnLate(ValueError):
    def __init__(self, record):
        super().__init__(SPAWN_LATE)
        self.record = record


def rerun_identity(run_id, k, work_root):
    """The one derivation of a rerun's names and paths (design v10.1 §2.1). Byte-identical copy in
    a4_action_common_v24.py; a test asserts both give the same results."""
    if run_id not in LQ_RUN_IDS or k not in (1, 2, 3):
        raise ValueError("rerun identity outside the 12 L/Q runs or reservations 1-3")
    entry = "a4_dr_%s" % run_id if k == 1 else "a4_dr_%s_k%d" % (run_id, k)
    root = "%s/%s" % (str(work_root).rstrip("/"), entry)
    return {"run_id": run_id, "k": k, "entry": entry, "attempt_id": "a4_dr_k%d_%s" % (k, run_id),
            "task_root": root, "request": root + "/request_%s.json" % run_id,
            "policy": root + "/policy_%s.json" % run_id, "output_dir": root + "/runs/%s/training" % run_id,
            "readbacks": [entry + "_r%d" % i for i in (1, 2, 3)]}

