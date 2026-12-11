"""Bindings V10 for executor v11 (v21 readback coexistence with CL107).

- Plans: the V7–V9 bytes (upload, raw launch, raw readback), unchanged.
- COEXISTENCE_DECISION_V1.json and OTHER_MAINLINE_REPLY_V1.md: byte copies of POST_20261108_CL107_COEXISTENCE (the user's
  CL107 decision verbatim and the reply the user relayed), the files the readback approval binds.
- COEXISTENCE_PROCESSES.json: the only extra same-account processes the readback probe may show, taken row for row from
  the read-only probe SERVER_PROBES/clock_20261108T1730 (17:29 local). Each entry gives exact comm and args and a
  maximum count. These processes may also hold the GPU.
- Request documents and fixed approval texts naming executor v11 and the v21 entries, the user's latest instruction
  verbatim, and an R1 template for the coexistence case.
Nothing here opens a gate or connects.
"""
from __future__ import annotations

import hashlib
import json
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import a4_action_common_v20 as c  # noqa: E402
import build_bindings_v3 as v3  # noqa: E402
import build_bindings_v9 as v9  # noqa: E402
from a4_action_wire_v3 import canonical, digest, new_file, require  # noqa: E402
from stabilization_artifacts_v5 import LOG_SCOPE, storage_scope  # noqa: E402

OUT = HERE / "BINDINGS_V10"
V9 = HERE / "BINDINGS_V9"
COEX = HERE.parent / "POST_20261108_CL107_COEXISTENCE"
PROBE = HERE / "SERVER_PROBES/clock_20261108T1730"
CL107_MARK = "/mnt/disk1/thsxw/unitraj_av2_v1/code/task_CL107_formal_v3/"
MAX_COUNT = {"job_formal.py": 1, "train_entry.py": 1, "pt_data_worker": 8}
TODAY = (v9.TODAY + " / 等我回来 / 现在是17：27，VPN已连接，现在你可以用现有时钟工具重测时钟。 / "
         "107要训练很多天，我们等不了，如果目前的链条读不了，那就只能修订了")
R1_COEXIST = ("R1 probe {label}: read-only ps -u thsxw and nvidia-smi, finished {finished}, stdout SHA-256 {stdout}; "
              "the executor's same-account/GPU check passed with the bound CL107 allow-list ({coexist_rows} CL107 "
              "processes seen, CL107 GPU {coexist_gpu_mib} MiB) and Claude's recorded inspection (SHA-256 {inspection}) "
              "found no other-mainline GPU job, idle waiter, preflight or launch tool other than CL107, which the user "
              "accepted to run alongside (coexistence decision SHA-256 {decision}).")


def fixed_text(entry, plan_sha, *, launch_output=None, readback=False):
    text = ("User delegation verbatim (2026-11-08 ~02:15 local, Claude Code session): \"%s\". User instructions "
            "verbatim (2026-11-08 ~09:25 to ~17:50 local): \"%s\". Standing R1 guarantee verbatim (user, 2026-11-06): "
            "\"%s\". Under that delegation and after the cross-family binding review of execute_delegated_action_v11.py, "
            "the v21 entries and these bindings passed, Claude Opus 5.5 approves %s ATTEMPT1, one action under final plan "
            "SHA-256 %s, one SSH connection, no retry, no cleanup, no automatic reconnect, keeping "
            "read2-final-20261105-hold in effect." % (v3.DELEGATION, TODAY, v3.STANDING_R1, entry, plan_sha))
    if launch_output is not None:
        text += " Scopes: %s. %s. %s." % (c.SIGNAL_SCOPE, c.UNKNOWN_SCOPE, storage_scope(launch_output))
    if readback:
        text += (" The readback uses no GPU; when the other mainline's CL107 runs, it runs alongside under the user's "
                 "coexistence decision and the reply bound in the approval.")
        text += " Scopes: %s. %s. %s." % (c.PROC_SCOPE, c.UNKNOWN_SCOPE, LOG_SCOPE)
    return text


def save(path, raw):
    new_file(path, raw)
    return {"path": str(path.resolve()), "sha256": digest(raw)}


def cl107_rows():
    lines = (PROBE / "stdout.txt").read_bytes().decode("utf-8").split("\n")
    rows = {}
    for line in lines[1:lines.index("===GPU")]:
        parts = line.split(None, 6)
        if len(parts) == 7 and CL107_MARK in parts[6]:
            rows.setdefault((parts[5], parts[6]), 0)
            rows[(parts[5], parts[6])] += 1
    entries = []
    for (comm, args), seen in rows.items():
        kind = "pt_data_worker" if comm == "pt_data_worker" else (
            "job_formal.py" if "job_formal.py" in args else "train_entry.py")
        require(seen <= MAX_COUNT[kind], "observed more CL107 rows than allowed")
        entries.append({"comm": comm, "args": args, "max_count": MAX_COUNT[kind], "observed_count": seen,
                        "role": kind})
    require(sorted(e["role"] for e in entries) == ["job_formal.py", "pt_data_worker", "train_entry.py"],
            "CL107 rows differ from the probe's job_formal / train_entry / pt_data_worker")
    return entries


def main():
    OUT.mkdir()
    pins = {name: save(OUT / name, (V9 / name).read_bytes())
            for name in ("UPLOAD_FINAL.json", "RAW_LAUNCH_FINAL.json", "RAW_READBACK_FINAL.json")}
    require(all(pins[n]["sha256"] == c.sha(V9 / n) for n in pins), "V10 plans must equal the V9 bytes")
    launch = c.load_plan(pins["RAW_LAUNCH_FINAL.json"])
    c.load_plan(pins["RAW_READBACK_FINAL.json"])
    decision = save(OUT / "COEXISTENCE_DECISION_V1.json", (COEX / "CL107_COEXISTENCE_DECISION_V1.json").read_bytes())
    reply = save(OUT / "OTHER_MAINLINE_REPLY_V1.md", (COEX / "OTHER_MAINLINE_REPLY_V1.md").read_bytes())
    value = json.loads((OUT / "COEXISTENCE_DECISION_V1.json").read_bytes())
    require(value["other_mainline_reply_sha256"] == reply["sha256"], "decision does not bind this reply")
    processes = save(OUT / "COEXISTENCE_PROCESSES.json", canonical({
        "schema": "skillformer_a4_coexistence_processes_v1", "job": value["other_mainline_job_name"],
        "decision_sha256": decision["sha256"],
        "source_probe": {"path": str((PROBE / "PROBE.json").resolve()), "sha256": c.sha(PROBE / "PROBE.json"),
                         "stdout_sha256": c.sha(PROBE / "stdout.txt")},
        "processes": cl107_rows(), "gpu_allowed": True}))
    texts = {"upload": fixed_text(c.BUNDLE, pins["UPLOAD_FINAL.json"]["sha256"]),
             "raw_launch": fixed_text(c.RAW_TASK, pins["RAW_LAUNCH_FINAL.json"]["sha256"],
                                      launch_output=launch["limits"]["output_bytes"]),
             "raw_readback": fixed_text(c.RAW_READBACK, pins["RAW_READBACK_FINAL.json"]["sha256"], readback=True),
             "r1_template": v3.R1_TEMPLATE, "r1_coexist_template": R1_COEXIST,
             "vpn_template": v9.v6.VPN_TEMPLATE}
    texts_pin = save(OUT / "APPROVAL_TEXTS.json", json.dumps(texts, ensure_ascii=False, indent=1).encode("utf-8"))
    common = ("- Contract `SF-OBS-BOUNDARY-20261026-v1`; preregistration `0fa06289…`; chain v20 files unchanged "
              "(Codex fix4 PASS), run through the v21 entries `a4_action_gate_v21.py` / `a4_action_runner_v21.py` with "
              "`a4_action_coexist_v21.py`.\n"
              "- Executor `execute_delegated_action_v11.py`; VPN check done literally (escalated bare `rasdial`, "
              "`vpn_record_v2.py`); clock from a passing clock-tool entry.\n"
              "- Approval text = the fixed text below, one space, the R1 probe sentence (coexistence template when CL107 "
              "is present), one space, the VPN sentence (templates in `BINDINGS_V10/APPROVAL_TEXTS.json` `%s`).\n"
              % texts_pin["sha256"])
    docs = {
        "UPLOAD_REQUEST.md": "# Upload request: `%s` ATTEMPT1 (done 2026-11-08, PASS)\n\n%s- Final plan `%s`.\n\n"
                             "## Fixed approval text (exact)\n\n%s\n"
                             % (c.BUNDLE, common, pins["UPLOAD_FINAL.json"]["sha256"], texts["upload"]),
        "RAW_LAUNCH_REQUEST.md": "# Raw launch request: `%s` ATTEMPT1 (done 2026-11-08, LAUNCHED)\n\n%s- Final plan `%s`."
                                 "\n\n## Fixed approval text (exact)\n\n%s\n"
                                 % (c.RAW_TASK, common, pins["RAW_LAUNCH_FINAL.json"]["sha256"], texts["raw_launch"]),
        "RAW_READBACK_REQUEST.md": (
            "# Raw readback request: `%s` ATTEMPT1 (v21 coexistence)\n\n%s- Final plan `%s` (the reviewed V7 readback "
            "bytes). The readback uses no GPU. While the other mainline's CL107 runs on the GPU, the approval says so "
            "truthfully and binds the user's coexistence decision `%s` and the relayed reply `%s`; the probe admits only "
            "the CL107 processes listed in `COEXISTENCE_PROCESSES.json` `%s`. If CL107 is no longer visible, the "
            "approval says no other-mainline GPU job runs and the v20 path applies unchanged.\n\n"
            "## Fixed approval text (exact)\n\n%s\n"
            % (c.RAW_READBACK, common, pins["RAW_READBACK_FINAL.json"]["sha256"], decision["sha256"], reply["sha256"],
               processes["sha256"], texts["raw_readback"])),
    }
    docs = {name: save(OUT / name, text.encode("utf-8")) for name, text in docs.items()}
    print(json.dumps({"plans": pins, "decision": decision, "reply": reply, "processes": processes, "texts": texts_pin,
                      "docs": docs}, indent=1))


if __name__ == "__main__":
    main()
