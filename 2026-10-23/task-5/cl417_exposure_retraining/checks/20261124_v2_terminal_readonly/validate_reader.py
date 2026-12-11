import contextlib
import io
import json
import re
import sys
from pathlib import Path
from types import SimpleNamespace
from unittest.mock import patch


script = Path(__file__).with_name("read_terminal_241.sh")
source = script.read_bytes()
assert b"\r" not in source
assert source.startswith(b"nvidia-smi ")
program = source.split(b"<<'PY'\n", 1)[1].rsplit(b"\nPY", 1)[0]
body = program.rsplit(b"\n\ntry:\n    raise SystemExit(main())", 1)[0]
scope = {}
with patch.dict(sys.modules, {"pwd": SimpleNamespace()}):
    exec(compile(body, str(script), "exec"), scope)
wrapper = Path(__file__).resolve().parents[3] / "cl131_post_seed2_tools/phase_b/ssh_log.py"
wrapper_source = wrapper.read_text(encoding="utf-8")
deny = re.search(r'DENY = re.compile\(r"([^"]+)"\)', wrapper_source).group(1)
assert not re.search(deny, source.decode("ascii"))

fixture_payload = b"bound payload fixture"
scope["payload_sha"] = scope["hashlib"].sha256(fixture_payload).hexdigest()
regular = {"started_runs": [scope["run_id"]], "state": "completed_finished",
           "result": {"terminal_state": "finished"}, "time_ns": 1}
good = json.dumps(regular).encode()

cases = [
    ("W4 match", good, fixture_payload, 0, True),
    ("outer state differs", good.replace(b"completed_finished", b"run_failed"), fixture_payload, 4, True),
    ("inner state differs", good.replace(b'"finished"', b'"stopped"'), fixture_payload, 4, True),
    ("duplicate key", good.replace(b"{", b'{"state":"completed_finished",', 1), fixture_payload, 3, True),
    ("nonstandard JSON number", good.replace(b'"time_ns": 1', b'"time_ns": NaN'), fixture_payload, 3, True),
    ("run ID differs", good.replace(scope["run_id"].encode(), b"other-run"), fixture_payload, 3, True),
    ("payload differs", good, b"wrong payload", 3, False),
]

for label, record, payload, expected_rc, expected_read in cases:
    paths_read = []

    def read_fixture(path):
        paths_read.append(path.name)
        return {"job_payload.json": payload, "job.pid": b"3011940", "terminal.json": record}[path.name]

    scope["read_owned_regular"] = read_fixture
    scope["pwd"] = SimpleNamespace(getpwuid=lambda _: SimpleNamespace(pw_name="thsxw"))
    scope["os"] = SimpleNamespace(geteuid=lambda: 1000)
    with patch.object(type(scope["job_dir"]), "resolve", return_value=scope["job_dir"]):
        with contextlib.redirect_stdout(io.StringIO()):
            observed_rc = scope["main"]()
    observed_read = "terminal.json" in paths_read
    print(f"{label}: observed rc={observed_rc}, read={observed_read}; expected rc={expected_rc}, read={expected_read}")
    assert (observed_rc, observed_read) == (expected_rc, expected_read)
