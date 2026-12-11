import argparse
import base64
import json

from transport import RECORDS, T5, logged, script_body, sha


parser = argparse.ArgumentParser()
parser.add_argument("--setup-sha", required=True)
parser.add_argument("--source-wire-sha", required=True)
args = parser.parse_args()
wire = (RECORDS / "source_142_wire.json").read_bytes()
if sha(wire) != args.source_wire_sha:
    raise ValueError("142 source wire digest differs")
payload = {"source": json.loads(wire), "source_wire_sha256": sha(wire), "helpers": {}}
for filename, digest in (("trial_data.py", "3d6af5d10f212456a44d0daf58eb6ee7c7d8b57883e2dc4b8c21f0ffffa3a393"),
                         ("trial_import_route_r4.py", "8310fde5bb6c16aa2c96d73a9ae395bee7a1d769b0537e9fa0b08328160ef0b8")):
    raw = (T5 / "cl722_mtr_trial_dispatch" / filename).read_bytes()
    if sha(raw) != digest:
        raise ValueError(f"loader helper digest differs {filename}")
    payload["helpers"][filename] = {"content_b64": base64.b64encode(raw).decode("ascii"), "sha256": digest}
setup = base64.b64encode(script_body("setup_118.py", args.setup_sha)).decode("ascii")
code = f"import base64; exec(compile(base64.b64decode({setup!r}), 'setup_118.py', 'exec'))"
logged("118", ["python3", "-I", "-B", "-c", code], "setup_118_ssh.txt",
       json.dumps(payload, separators=(",", ":")).encode("utf-8"), ("setup_118.py", args.setup_sha), stream=True)
