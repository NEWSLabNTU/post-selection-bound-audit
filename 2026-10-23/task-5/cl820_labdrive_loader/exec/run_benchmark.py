import argparse
import base64
import json

from transport import HERE, logged, script_body, sha


def payload_entry(path, expected):
    raw = path.read_bytes()
    if sha(raw) != expected:
        raise ValueError(f"Pinned benchmark input digest differs: {path}")
    return {"base64": base64.b64encode(raw).decode("ascii"), "sha256": expected}


def main():
    parser = argparse.ArgumentParser()
    for item in ("benchmark", "bootstrap", "binding", "plan"):
        parser.add_argument("--" + item + "-sha", required=True)
    args = parser.parse_args()
    name = "install_benchmark_118.py"
    program = base64.b64encode(script_body(name, args.bootstrap_sha)).decode("ascii")
    code = f"import base64; exec(compile(base64.b64decode({program!r}), {name!r}, 'exec'))"
    payload = {
        "benchmark_118.py": payload_entry(HERE / "benchmark_118.py", args.benchmark_sha),
        "ACCEPTANCE_PLAN.md": payload_entry(HERE / "ACCEPTANCE_PLAN_r4.md", args.plan_sha),
        "sample1024_bindings.json": payload_entry(HERE / "records/sample1024_bindings.json", args.binding_sha),
    }
    logged("118", ["python3", "-I", "-B", "-S", "-c", code], "benchmark_118_ssh.txt",
           json.dumps(payload, separators=(",", ":")).encode("utf-8"), (name, args.bootstrap_sha), stream=True)


if __name__ == "__main__":
    main()
