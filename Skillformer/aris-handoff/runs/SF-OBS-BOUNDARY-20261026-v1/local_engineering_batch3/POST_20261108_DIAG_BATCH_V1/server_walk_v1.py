# -*- coding: utf-8 -*-
"""Server walk of the whole diagnostic batch chain under test entry names (test only; never registered).

The real executor v13, the real gate v23 (as a child process, through walk_gate_v1), the real runner v23 (in process,
with a real SSH Popen) and the real server files carry three actions over real SSH on a COPY of the live policy:
upload of the real bundle to a4_diagt_bundle_<label>, launch of the real 18-run spec to a4_diagt_task_<label>, and,
once the batch is terminal, its readback with local acceptance. Only walk_patch_v1 differs from the real action: the
entry names, and a 60 s per-run limit, so every run ends while still loading data (no training).
Each action needs its own fresh read-only probe (with Claude's inspection) and its own VPN check, as for the real
actions. The real clock entry is used.
Records go to test-evidence/<label>/ (the chain keeps policy-copy records there).
usage: python -I -B server_walk_v1.py prepare <label>
       python -I -B server_walk_v1.py run <label> {upload|launch|readback} <probe_label> <vpn_label>
"""
from __future__ import annotations

import json
import os
import subprocess
import sys
from datetime import datetime, timedelta, timezone
from pathlib import Path

HERE = Path(__file__).resolve().parent
CLOCK_LABEL = "scaleout_clock_remeasure_rb1108a"
WALK_LAUNCH_SECONDS = 3600


def setup(label):
    os.environ["SF_WALK_LABEL"] = label
    sys.path.insert(0, str(HERE))
    import walk_patch_v1  # noqa: F401  (applies the patches before anything else binds the chain)
    import execute_delegated_action_v13 as ex
    return ex


def folder(label):
    return HERE / "test-evidence" / ("walk_" + label)


def prepare(label):
    ex = setup(label)
    c = ex.c
    import prepare_diag_batch_v1 as prep
    import build_bindings_diag_v1 as bind
    root = folder(label)
    root.mkdir(parents=True, exist_ok=False)
    prep.LAUNCH_SECONDS = WALK_LAUNCH_SECONDS
    rel = "test-evidence/walk_%s/" % label
    manifest = prep.render(rel + "DRAFTS_W")
    expiry = (datetime.now(timezone.utc) + timedelta(hours=4)).replace(microsecond=0).isoformat()
    bind.main(rel + "DRAFTS_W", rel + "BINDINGS_W", expiry)
    (root / "policy.json").write_bytes(c.LIVE_POLICY.read_bytes())
    review = root / "review"
    review.mkdir()
    (review / "RESPONSE_TEXT.md").write_bytes(b"VERDICT: PASS\n\nSERVER WALK ONLY (test entries, synthetic review)\n")
    bindings = root / "BINDINGS_W"
    files = {str(Path(ex.__file__).resolve()): c.sha(ex.__file__)}
    for path in (HERE / "walk_gate_v1.py", ex.RUNNER, ex.DECISIONS_RECORD, ex.COEXIST_DIR / ex.DECISION_FILE,
                 ex.COEXIST_DIR / ex.REPLY_FILE):
        files[str(path.resolve())] = c.sha(path)
    for path in sorted(bindings.iterdir()):
        if path.is_file():
            files[str(path.resolve())] = c.sha(path)
    (review / "REQUEST_RECORD.json").write_text(json.dumps({"files": files}, indent=1), encoding="utf-8")
    print(json.dumps({"root": str(root), "manifest": manifest, "auth_expires": expiry,
                      "entries": [c.BUNDLE, c.TASKS[c.STAGE], c.READBACKS[c.STAGE]],
                      "run_limits": c.RUN_LIMITS}, indent=1))


def run(label, action, probe_label, vpn_label):
    ex = setup(label)
    import a4_action_runner_v23 as runner
    root = folder(label)
    ex.GATE = HERE / "walk_gate_v1.py"
    env = dict(os.environ, SF_WALK_LABEL=label)

    def real_popen(*args, **kwargs):  # the real SSH, injected because the policy is a copy
        return subprocess.Popen(*args, **kwargs)

    class Done:
        def __init__(self, code, out, err):
            self.returncode, self.stdout, self.stderr = code, out, err

    def process(argv, **kwargs):
        if argv[3] == str(ex.GATE):
            return subprocess.run(argv, env=env, **kwargs)
        assert argv[3] == str(ex.RUNNER), argv
        import contextlib
        import io
        out, err = io.StringIO(), io.StringIO()
        with contextlib.redirect_stdout(out), contextlib.redirect_stderr(err):
            code = runner.main(argv[4:], popen=real_popen)
        return Done(code, out.getvalue().encode(), err.getvalue().encode())
    code = ex.main(action, str(root / "review" / "RESPONSE_TEXT.md"), probe_label, vpn_label, CLOCK_LABEL,
                   policy_path=root / "policy.json", process=process, out_root=root / "runs",
                   bindings=root / "BINDINGS_W")
    print("EXECUTOR_EXIT", code)
    return code


if __name__ == "__main__":
    if len(sys.argv) == 3 and sys.argv[1] == "prepare":
        prepare(sys.argv[2])
    elif len(sys.argv) == 6 and sys.argv[1] == "run":
        raise SystemExit(run(*sys.argv[2:]))
    else:
        raise SystemExit(__doc__)
