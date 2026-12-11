"""Record the user's VPN check, done literally (method: D0B08_VPN_CHECK_METHOD_USER_VERBATIM_V2.md). Never escalated.

The method is "单独对命令 `rasdial`（不带任何参数）申请提权，并写方法记录". So the escalated call is the bare command `rasdial`
and nothing else: no script, no redirect. This recorder runs before and after that call, without escalation:

  1. begin  <label>
     Creates VPN_CHECKS/<label>/ exclusively and writes BEGIN.json with the start time T0. Run immediately before the
     escalated call.
  2. (the escalated call: exactly `rasdial`, for example a Claude Code PowerShell tool call with
     dangerouslyDisableSandbox=true, or Codex with sandbox_permissions=require_escalated)
  3. finish <label> --escalated-call <context> --exit-code <n> --stdout-file <file>
     <file> holds the call's output, transcribed verbatim from the tool result by the operator (UTF-8). Writes stdout.txt
     (those bytes), METHOD_RECORD.json and, only if the check passes, VPN_EVIDENCE_V1.json (the canonical record the v20
     gate validates).

The check passes when the exit code is 0, a line equals NEWSLAB442, the declared context is in ESCALATED_CALLS, and finish
runs within MAX_SPAN seconds of begin. The evidence's observed_at_utc is T0 floored to the second: the output was observed
after T0, so freshness can be understated and is never overstated. Neither step can observe the sandbox or the tool
result; the method record says so (operator declaration and transcription). Labels are plain names (LABEL); a path, an
empty name or a `..` segment is refused before anything is created. No reconnect (never `rasdial NEWSLAB442`), no
credentials, no retry.
"""
from __future__ import annotations

import argparse
import json
import re
import sys
from datetime import datetime
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import a4_action_common_v20 as c  # noqa: E402
from a4_action_wire_v3 import canonical, digest, new_file, now  # noqa: E402

ROOT = HERE / "VPN_CHECKS"
LABEL = re.compile(r"[A-Za-z0-9][A-Za-z0-9_-]{0,63}")
MAX_SPAN = 120
ESCALATED_CALLS = {
    "claude_code_powershell_tool_call_dangerouslyDisableSandbox_true":
        "Claude Code PowerShell tool call with dangerouslyDisableSandbox=true whose whole command is: rasdial",
    "codex_sandbox_permissions_require_escalated":
        "Codex command with sandbox_permissions=require_escalated whose whole command is: rasdial",
}
NEWSLAB = re.compile(r"(?m)^\s*NEWSLAB442\s*$")
BEGIN_SCHEMA = "skillformer_a4_vpn_check_begin_v2"
RECORD_SCHEMA = "skillformer_a4_vpn_check_method_v2"


def folder(label, root=None):
    """The check's directory; refuses anything but a plain name directly under the root."""
    if not isinstance(label, str) or LABEL.fullmatch(label) is None:
        raise ValueError("VPN check label must be a plain name matching %s" % LABEL.pattern)
    base = Path(root or ROOT).resolve()
    path = (base / label).resolve()
    if path.parent != base:
        raise ValueError("VPN check directory is not directly under its root")
    return path


def observed_from(begin_at):
    """The evidence time: the start time floored to the second (as an ISO string with offset)."""
    return datetime.fromisoformat(begin_at).replace(microsecond=0).isoformat()


def begin(label, *, root=None):
    out = folder(label, root)
    out.parent.mkdir(parents=True, exist_ok=True)
    out.mkdir(exist_ok=False)
    record = {"schema": BEGIN_SCHEMA, "label": label, "begin_at_utc": now().isoformat(),
              "method_document_sha256": c.VPN_METHOD_SHA,
              "next": "one escalated call whose whole command is: rasdial; then finish"}
    new_file(out / "BEGIN.json", canonical(record))
    print(json.dumps(record, indent=1))
    return 0


def finish(label, escalated_call, exit_code, stdout_file, *, root=None):
    out = folder(label, root)
    start = json.loads((out / "BEGIN.json").read_bytes())
    if start.get("schema") != BEGIN_SCHEMA or start.get("label") != label:
        raise ValueError("BEGIN.json does not belong to this label")
    raw = Path(stdout_file).read_bytes()
    new_file(out / "stdout.txt", raw)  # exclusive: finish runs once per label
    text = raw.decode("utf-8").replace("\r\n", "\n")
    finished = now()
    span = (finished - datetime.fromisoformat(start["begin_at_utc"])).total_seconds()
    present = NEWSLAB.search(text) is not None
    passed = (type(exit_code) is int and exit_code == 0 and present and escalated_call in ESCALATED_CALLS
              and 0 <= span <= MAX_SPAN)
    record = {"schema": RECORD_SCHEMA, "label": label, "argv": ["rasdial"], "separate_call": True,
              "escalated_call": escalated_call, "escalated_call_description": ESCALATED_CALLS.get(escalated_call),
              "stdout_source": "transcribed verbatim by the operator from the escalated call's tool result",
              "method_document_sha256": c.VPN_METHOD_SHA, "exit_code": exit_code, "stdout": text,
              "stdout_sha256": digest(raw), "newslab442_present": present, "begin_at_utc": start["begin_at_utc"],
              "finish_at_utc": finished.isoformat(), "span_seconds": round(span, 3), "max_span_seconds": MAX_SPAN,
              "observed_at_utc": observed_from(start["begin_at_utc"]), "vpn_check_pass": passed,
              "reconnect_attempted": False, "credentials_entered": False, "server_connection_attempted": False,
              "retry": False}
    new_file(out / "METHOD_RECORD.json", canonical(record))
    if passed:
        new_file(out / "VPN_EVIDENCE_V1.json", canonical({
            "argv": ["rasdial"], "exit_code": 0, "method_sha256": c.VPN_METHOD_SHA,
            "observed_at_utc": record["observed_at_utc"], "require_escalated": True, "stdout": text}))
    print(json.dumps(record, indent=1, ensure_ascii=False))
    return 0 if passed else 2


def cli(argv=None):
    parser = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    sub = parser.add_subparsers(dest="mode", required=True)
    one = sub.add_parser("begin")
    one.add_argument("label")
    two = sub.add_parser("finish")
    two.add_argument("label")
    two.add_argument("--escalated-call", required=True, choices=sorted(ESCALATED_CALLS))
    two.add_argument("--exit-code", required=True, type=int)
    two.add_argument("--stdout-file", required=True, type=Path)
    args = parser.parse_args(argv)
    if args.mode == "begin":
        return begin(args.label)
    return finish(args.label, args.escalated_call, args.exit_code, args.stdout_file)


if __name__ == "__main__":
    raise SystemExit(cli())
