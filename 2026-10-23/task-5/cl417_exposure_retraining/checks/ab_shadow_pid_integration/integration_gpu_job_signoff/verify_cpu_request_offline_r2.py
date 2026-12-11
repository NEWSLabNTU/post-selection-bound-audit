"""Offline check of the frozen 241 request and final job bytes. No SSH."""
import ast
import copy
import json
from pathlib import Path
import runpy
import subprocess

import build_cpu_request_r2 as builder
from build_job_signoff import bound_modules

HERE = Path(__file__).resolve().parent
WRAPPER = HERE.parents[3] / "cl131_post_seed2_tools/phase_b/ssh_log.py"
SHELL = Path("C:/Program Files/Git/bin/bash.exe")


def check(name, observed, expected):
    print(json.dumps({"check": name, "observed": observed, "expected": expected},
                     sort_keys=True), flush=True)
    if observed != expected:
        raise RuntimeError(name)


def main():
    expect = json.loads((HERE / "FROZEN_241_CPU_STATIC_STAGE_REQUEST_r2.json").read_bytes())
    request = (HERE / builder.REQUEST).read_bytes()
    generated, review, scope = builder.assemble()
    check("request reassembly", [builder.sha(request), len(request), request == generated, review == expect],
          [expect["request_sha256"], expect["request_bytes"], True, True])
    check("live scope input fits the 900 second preparation ceiling",
          [scope == json.loads((HERE / "PREPARE_SCOPE_LIVE_TEMPLATE_r2.json").read_bytes()),
           scope["prepare_seconds"] + expect["remote_timeout_s"]], [True, 900])
    tree_bytes = request.split(builder.HEAD.encode(), 1)[1].rsplit(b"CL417_CPU_STATIC_PY\n", 1)[0]
    tree = ast.parse(tree_bytes)
    assignment = tree.body[1]
    encoded, roles, deploy = ast.literal_eval(assignment.value)
    stage_path = HERE / "cpu_static_stage_241_r2.py"
    stage = runpy.run_path(str(stage_path))
    decoded = stage["decode_bundle"](encoded, roles)
    import build_cpu_request as first_builder
    first_raw = (HERE / first_builder.REQUEST).read_bytes()
    first_tree = ast.parse(first_raw.split(first_builder.HEAD.encode(), 1)[1]
                          .rsplit(b"CL417_CPU_STATIC_PY\n", 1)[0])
    first_encoded, first_roles, first_deploy = ast.literal_eval(first_tree.body[1].value)
    first_stage = runpy.run_path(str(HERE / "cpu_static_stage_241.py"))
    check("transport repair preserves every original file byte and deploy field",
          [decoded == first_stage["decode_bundle"](first_encoded, first_roles), deploy == first_deploy,
           roles == first_roles], [True, True, True])
    check("embedded Python matches reviewed file", builder.sha(tree_bytes[tree_bytes.index(b"import gzip"):].rstrip()),
          builder.sha(("import gzip" + stage_path.read_text("utf-8").split("import gzip", 1)[1]).rstrip().encode()))
    check("decoded roles and regular bytes", [len(decoded), sum(map(len, decoded.values()))], [42, 13052405])
    changed = copy.deepcopy(roles)
    name = "staged/deploy/job/job.json"
    changed[name]["sha256"] = "0" * 64
    try:
        stage["decode_bundle"](encoded, changed)
    except ValueError as exc:
        rejection = str(exc)
    else:
        rejection = None
    check("one changed role digest is rejected", rejection, "bundle digest differs: " + name)
    check("attempt flag, approval and launch entry are absent from generated write set",
          [name for name in decoded if name in stage["FORBIDDEN"]], [])
    check("input manifest bytes match both exact copies",
          builder.sha(decoded["inputs/frozen/frozen_h_manifest.jsonl"]),
          builder.sha(decoded["staged/deploy/frozen/frozen_h_manifest.jsonl"]))
    check("native static files include 14 programs plus six dynamic files",
          len(deploy["files"]), 20)
    check("real H5 mtime is collected at 241", deploy["input_roots"][0]["mtime_seconds"], None)
    job_payload = json.loads(decoded["staged/deploy/job/job_payload.json"])
    job = json.loads(decoded[name])
    check("job binds exact payload", job["job_payload_sha256"],
          builder.sha(decoded["staged/deploy/job/job_payload.json"]))
    check("job binds four exact frozen artefacts", job["frozen_sha"],
          {key: builder.sha(decoded["staged/deploy/frozen/" + key]) for key in job["frozen_sha"]})
    functions = bound_modules(job_payload)
    config = functions["run_config"](job_payload["runs"][0], {"frozen_sha": job["frozen_sha"]})
    check("review view is the actual native run-config document",
          json.loads((HERE / "PREVIEW_NATIVE_CONFIG.json").read_bytes()) == config, True)
    check("hardware-independent predicted native config SHA recorded",
          len(builder.sha(functions["config_bytes"](config))), 64)
    print(json.dumps({"expected_native_config_sha256": builder.sha(functions["config_bytes"](config))},
                     sort_keys=True), flush=True)
    wrapper = WRAPPER.read_bytes()
    check("transport wrapper is unchanged", builder.sha(wrapper),
          "a921bbcccfaa8e6647291d72f8651666ff7786c9a075389d73f832d0a3abe3a2")
    rules = runpy.run_path(str(WRAPPER))
    check("wrapper pattern admission", bool(rules["DENY"].search(request.decode())
                                            or rules["RM"].search(request.decode())), False)
    check("first external remote command",
          next(line for line in request.decode().splitlines() if "$(" in line),
          "gpu=$(nvidia-smi --query-gpu=index,pci.bus_id,uuid --format=csv,noheader -i 1)")
    body = stage_path.read_text("utf-8")
    check("only remote subprocess primitives are bounded stdlib child and findmnt",
          sorted(node.func.attr for node in ast.walk(ast.parse(body))
           if isinstance(node, ast.Call) and isinstance(node.func, ast.Attribute)
           and isinstance(node.func.value, ast.Name) and node.func.value.id == "subprocess"),
          ["Popen", "run"])
    syntax = subprocess.run([str(SHELL), "-n", str(HERE / builder.REQUEST)],
                            stdin=subprocess.DEVNULL, capture_output=True, timeout=15)
    check("Git Bash parses without executing", [syntax.returncode, syntax.stderr.decode()], [0, ""])


if __name__ == "__main__":
    main()
