"""Write the two exact v0b01 approval records from the saved user message."""
from __future__ import annotations

import json
from pathlib import Path


HERE = Path(__file__).resolve().parent
VERBATIM = (HERE / "V0B01_USER_EXECUTION_APPROVAL_VERBATIM_V1.txt").read_text(
    encoding="utf-8")


def record(action: str, minutes: int) -> dict:
    return {
        "schema": "skillformer_scaleout_batch_user_approval_v3_generic_coexistence",
        "batch_id": "v0b01",
        "action": action,
        "attempt_number": 1,
        "user_approval_verbatim": VERBATIM,
        "other_mainline_hold_until_release_verbatim": (
            "occupancy window 为 v0b01-hold，由用户担保，尚未释放；成功收尾先 "
            "record-result 并确认全锁，再自动释放；其他情况 hold 保留等用户决定。"),
        "other_mainline_server_action_running_user_confirmed": False,
        "other_mainline_next_preflight_or_launch_at_least_minutes_user_confirmed": minutes,
        "request_document_sha256": "df3071e1c1913939239b3fb5de1db069e2d193e624ffd56ba5152c0bac4d335c",
        "runner_sha256": "a608442b8590b2a21a5d22d595ae0f62795ed5b3acee1ef117d415eec0fe646d",
        "plan_sha256": "64b824b36f5a38e659109d35b8e9796d383d2e2b4bfa2a4561223a794410d147",
        "review_response_sha256": "a16904b068a54139c719093c684f9097e5b02062c549a97d87b55e58baa285da",
        "review_status": "PASS",
        "coexistence_decision_path": None,
        "coexistence_decision_sha256": None,
        "coexistence_other_mainline_job_name": None,
        "coexistence_user_decision_verbatim": None,
        "coexistence_other_mainline_reply_sha256": None,
    }


for action, minutes, name in (
        ("control-upload", 20, "CONTROL_UPLOAD_approval.json"),
        ("batch-extract", 60, "BATCH_EXTRACT_approval.json")):
    raw = (json.dumps(record(action, minutes), indent=2, ensure_ascii=False)
           + "\n").encode("utf-8")
    with (HERE / name).open("xb") as handle:
        handle.write(raw)
