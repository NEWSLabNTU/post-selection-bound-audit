"""Synthetic read-only probe records for executor v11 tests and dry walks (never used against the live policy:
the executor refuses probes outside SERVER_PROBES and TEST labels there)."""
from __future__ import annotations

import hashlib
import json
from datetime import datetime, timedelta, timezone

import execute_delegated_action_v11 as ex

SESSION = [
    (2830553, 1, "Ss", "systemd", "/lib/systemd/systemd --user"),
    (2830554, 2830553, "S", "(sd-pam)", "(sd-pam)"),
    (2830560, 2830553, "Ssl", "pipewire", "/usr/bin/pipewire"),
    (2830561, 2830553, "Ssl", "pipewire-media-", "/usr/bin/pipewire-media-session"),
    (2830563, 2830553, "Ssl", "user-session-he", "/snap/snapd-desktop-integration/391/usr/bin/user-session-helper "
                                                 "/snap/snapd-desktop-integration/391/usr/bin/snapd-desktop-integration"),
    (2830619, 2830553, "Ss", "dbus-daemon", "/usr/bin/dbus-daemon --session --address=systemd: --nofork --nopidfile "
                                            "--systemd-activation --syslog-only"),
    (2830642, 2830553, "Ssl", "xdg-document-po", "/usr/libexec/xdg-document-portal"),
    (2830646, 2830553, "Ssl", "xdg-permission-", "/usr/libexec/xdg-permission-store"),
    (2830719, 1, "Ss", "python3", "/usr/bin/python3 -B /mnt/disk1/thsxw/unitraj_av2_v1/code/"
                                  "task_CL98_ledger_autobot_training/production_entry.py --config /mnt/disk1/thsxw/"
                                  "unitraj_av2_v1/configs/task_CL98_ledger_autobot_training/production.json serve"),
]


def stdout(*, extra=(), sshd=1, gpu="17074, 32607, 0", apps=("3142432, 17042",), chain_break=False):
    rows = ["    PID    PPID     SID STAT     ELAPSED COMMAND         COMMAND"]
    rows += ["%d %d %d %s 1-12:53:21 %s %s" % (pid, ppid, pid, stat, comm, args) for pid, ppid, stat, comm, args in SESSION]
    for i in range(sshd):
        rows.append("%d 3149180 3149180 S 00:00 sshd sshd: thsxw@notty" % (3149220 - 10 * i))
    parent = 3149220
    for i, (comm, args) in enumerate(zip(("sh", "timeout", "sh", "ps"), ex.PROBE_CHAIN)):
        pid = 3149221 + i
        rows.append("%d %d 3149221 S 00:00 %s %s" % (pid, 1 if chain_break and i == 2 else parent, comm, args))
        parent = pid
    rows += list(extra)
    rows += ["===GPU", gpu, "===APPS", *apps]
    return ("\n".join(rows) + "\n").encode("utf-8")


def write(root, label, *, raw=None, age=5, outcome="COMPLETED", argv=None, verdict="CLEAR", inspect=True,
          inspected_sha=None):
    folder = root / label
    folder.mkdir(parents=True)
    raw = stdout() if raw is None else raw
    (folder / "stdout.txt").write_bytes(raw)
    (folder / "stderr.txt").write_bytes(b"")
    finished = datetime.now(timezone.utc) - timedelta(seconds=age)
    sha = hashlib.sha256(raw).hexdigest()
    record = {"label": label, "argv": argv or [str(i) for i in ex.probe_tool.transport.ssh_argv(ex.probe_tool.REMOTE)],
              "read_only": True, "connections": 1, "retry": False, "outcome": outcome,
              "exit_code": 0 if outcome == "COMPLETED" else 255, "error": None,
              "started_at_utc": (finished - timedelta(seconds=1)).isoformat(), "finished_at_utc": finished.isoformat(),
              "stdout_sha256": sha, "stderr_sha256": hashlib.sha256(b"").hexdigest()}
    (folder / "PROBE.json").write_text(json.dumps(record, indent=1) + "\n", encoding="utf-8")
    if inspect:
        (folder / "INSPECTION.json").write_text(json.dumps({
            "probe_label": label, "stdout_sha256": inspected_sha or sha, "verdict": verdict,
            "inspected_by": "SYNTHETIC TEST ONLY"}), encoding="utf-8")
    return label
