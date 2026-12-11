"""The user's VPN check as its own call (method: D0B08_VPN_CHECK_METHOD_USER_VERBATIM_V2.md).

One no-argument `rasdial` (it only lists connections), run by this script when the operator has started the script itself
as a separate escalated call, for example a Claude Code tool call with the sandbox disabled, or a Codex call with
sandbox_permissions=require_escalated. The operator states that context with --escalated-call, and the method record keeps
it verbatim. The script cannot observe the sandbox itself, so it records the declaration and does not claim more.

Writes VPN_CHECKS/<label>/ exclusively:
- METHOD_RECORD.json, always: argv, the declared escalated call, separate_call true, outcome (COMPLETED / NONZERO_EXIT /
  TIMEOUT / STARTUP_ERROR), exit code, decoded stdout, NEWSLAB442 present, no reconnect, no credentials, no server
  connection, timestamps;
- stdout.bin and stderr.bin, always: the raw bytes;
- VPN_EVIDENCE_V1.json, only when rasdial completed with exit 0, a line equal to NEWSLAB442 is present and the declared
  context is one of ESCALATED_CALLS. It is the canonical record the v20 gate validates, with require_escalated true.
Exit 0 only when VPN_EVIDENCE_V1.json was written. No reconnect (never `rasdial NEWSLAB442`), no credentials, no retry.

usage: python -I -B vpn_check_v1.py <label> --escalated-call <context>
"""
from __future__ import annotations

import argparse
import json
import re
import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import a4_action_common_v20 as c  # noqa: E402
from a4_action_wire_v3 import canonical, digest, new_file, now  # noqa: E402

ROOT = HERE / "VPN_CHECKS"
ESCALATED_CALLS = {
    "claude_code_tool_call_dangerouslyDisableSandbox_true":
        "Claude Code Bash/PowerShell tool call with dangerouslyDisableSandbox=true running only this script",
    "codex_sandbox_permissions_require_escalated":
        "Codex command with sandbox_permissions=require_escalated running only this script",
}
NEWSLAB = re.compile(r"(?m)^\s*NEWSLAB442\s*$")


def decode(raw):
    try:
        return raw.decode("utf-8")
    except UnicodeDecodeError:
        return raw.decode("gbk", "replace")  # this host's console code page when rasdial prints Chinese


def main(label, escalated_call, *, runner=subprocess.run, root=None):
    out = Path(root or ROOT) / label
    out.parent.mkdir(parents=True, exist_ok=True)
    out.mkdir(exist_ok=False)
    started = now()
    outcome, code, stdout, stderr, error = "COMPLETED", None, b"", b"", None
    try:
        done = runner(["rasdial"], stdin=subprocess.DEVNULL, capture_output=True, timeout=60, shell=False)
        code, stdout, stderr = done.returncode, done.stdout or b"", done.stderr or b""
        if code != 0:
            outcome = "NONZERO_EXIT"
    except subprocess.TimeoutExpired as exc:
        outcome, stdout, stderr, error = "TIMEOUT", exc.stdout or b"", exc.stderr or b"", str(exc)[:500]
    except OSError as exc:
        outcome, error = "STARTUP_ERROR", (str(exc) or type(exc).__name__)[:500]
    finished = now()
    (out / "stdout.bin").write_bytes(stdout)
    (out / "stderr.bin").write_bytes(stderr)
    text = decode(stdout).replace("\r\n", "\n")
    present = NEWSLAB.search(text) is not None
    passed = outcome == "COMPLETED" and code == 0 and present and escalated_call in ESCALATED_CALLS
    record = {"schema": "skillformer_a4_vpn_check_method_v1", "label": label, "argv": ["rasdial"],
              "separate_call": True, "escalated_call": escalated_call,
              "escalated_call_description": ESCALATED_CALLS.get(escalated_call),
              "method_document_sha256": c.VPN_METHOD_SHA, "outcome": outcome, "exit_code": code, "error": error,
              "stdout": text, "stdout_sha256": digest(stdout), "stderr_sha256": digest(stderr),
              "newslab442_present": present, "vpn_check_pass": passed, "reconnect_attempted": False,
              "credentials_entered": False, "server_connection_attempted": False, "retry": False,
              "started_at_utc": started.isoformat(), "finished_at_utc": finished.isoformat()}
    new_file(out / "METHOD_RECORD.json", (json.dumps(record, indent=1, ensure_ascii=False) + "\n").encode("utf-8"))
    if passed:
        new_file(out / "VPN_EVIDENCE_V1.json", canonical({
            "argv": ["rasdial"], "exit_code": 0, "method_sha256": c.VPN_METHOD_SHA,
            "observed_at_utc": finished.replace(microsecond=0).isoformat(), "require_escalated": True, "stdout": text}))
    print(json.dumps(record, indent=1, ensure_ascii=False))
    return 0 if passed else 2


def cli(argv=None):
    parser = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    parser.add_argument("label")
    parser.add_argument("--escalated-call", required=True, choices=sorted(ESCALATED_CALLS))
    args = parser.parse_args(argv)
    return main(args.label, args.escalated_call)


if __name__ == "__main__":
    raise SystemExit(cli())
