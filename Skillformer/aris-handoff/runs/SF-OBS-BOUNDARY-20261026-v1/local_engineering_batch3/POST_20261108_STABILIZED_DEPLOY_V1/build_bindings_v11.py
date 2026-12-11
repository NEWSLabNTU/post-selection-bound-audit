# -*- coding: utf-8 -*-
"""Bindings V11 for executor v12 (Codex review 11): adds the user's other-mainline quiet confirmation.

- Plans, coexistence decision, reply and COEXISTENCE_PROCESSES.json: the V10 bytes, unchanged.
- QUIET_CONFIRMATION.json: the user's own confirmation for this readback (question and answer verbatim, the window start
  and its length in minutes), a byte copy of QUIET_CONFIRMATION_20261108_V1.json. Executor v12 derives
  `other_mainline_next_preflight_or_launch_at_least_minutes_user_confirmed` from it and stops before init when the
  remaining window is too short.
- Texts: the V10 texts with executor v12 named, the user's latest answer added, and a quiet-window sentence template;
  request documents regenerated to say the same.
Nothing here opens a gate or connects.
"""
from __future__ import annotations

import json
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import a4_action_common_v20 as c  # noqa: E402
from a4_action_wire_v3 import digest, new_file, require  # noqa: E402

OUT = HERE / "BINDINGS_V11"
V10 = HERE / "BINDINGS_V10"
COPIED = ("UPLOAD_FINAL.json", "RAW_LAUNCH_FINAL.json", "RAW_READBACK_FINAL.json", "COEXISTENCE_DECISION_V1.json",
          "OTHER_MAINLINE_REPLY_V1.md", "COEXISTENCE_PROCESSES.json")
QUIET_TEMPLATE = ("Other-mainline quiet window, the only basis of the quiet-window field for this action (the standing R1 "
                  "guarantee covered our training and is not used for it): the user's confirmation for this action "
                  "(SHA-256 {quiet}), answer verbatim \"{answer}\", covers {minutes} minutes from {start} (question "
                  "verbatim in that record; CL107 continuing to run is excluded); {remaining} minutes remain at approval, "
                  "at least the {needed} this action needs.")


def save(path, raw):
    new_file(path, raw)
    return {"path": str(path.resolve()), "sha256": digest(raw)}


def main():
    OUT.mkdir()
    pins = {name: save(OUT / name, (V10 / name).read_bytes()) for name in COPIED}
    require(all(pins[n]["sha256"] == c.sha(V10 / n) for n in COPIED), "V11 copies must equal the V10 bytes")
    quiet_raw = (HERE / "QUIET_CONFIRMATION_20261108_V1.json").read_bytes()
    quiet = json.loads(quiet_raw)
    require(quiet["schema"] == "skillformer_a4_other_mainline_quiet_confirmation_v1" and quiet["minutes"] == 5760
            and quiet["user_answer_verbatim"] == "至少4天", "quiet confirmation differs")
    pins["QUIET_CONFIRMATION.json"] = save(OUT / "QUIET_CONFIRMATION.json", quiet_raw)
    texts = json.loads((V10 / "APPROVAL_TEXTS.json").read_bytes())
    for key in ("upload", "raw_launch", "raw_readback"):
        require(texts[key].count("execute_delegated_action_v11.py") == 1, "executor name not found in " + key)
        texts[key] = texts[key].replace("execute_delegated_action_v11.py", "execute_delegated_action_v12.py").replace(
            "那就只能修订了\".", "那就只能修订了 / 至少4天\".")
        require("至少4天" in texts[key], "latest answer not added to " + key)
    texts["quiet_template"] = QUIET_TEMPLATE
    pins["APPROVAL_TEXTS.json"] = save(OUT / "APPROVAL_TEXTS.json",
                                       json.dumps(texts, ensure_ascii=False, indent=1).encode("utf-8"))
    for name in ("UPLOAD_REQUEST.md", "RAW_LAUNCH_REQUEST.md", "RAW_READBACK_REQUEST.md"):
        doc = (V10 / name).read_bytes().decode("utf-8")
        doc = doc.replace("execute_delegated_action_v11.py", "execute_delegated_action_v12.py").replace(
            "BINDINGS_V10/", "BINDINGS_V11/").replace("那就只能修订了\".", "那就只能修订了 / 至少4天\".")
        doc += ("\n- v12: `other_mainline_next_preflight_or_launch_at_least_minutes_user_confirmed` is derived from "
                "`BINDINGS_V11/QUIET_CONFIRMATION.json` `%s` (the user's answer \"至少4天\", 5,760 minutes from "
                "2026-11-08T10:15:00Z); the approval text adds the quiet-window sentence; missing or too short means "
                "no init.\n" % pins["QUIET_CONFIRMATION.json"]["sha256"])
        pins[name] = save(OUT / name, doc.encode("utf-8"))
    print(json.dumps(pins, indent=1))


if __name__ == "__main__":
    main()
