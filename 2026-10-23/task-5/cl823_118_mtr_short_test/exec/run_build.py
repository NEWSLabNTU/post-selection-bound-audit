import base64
import json

from remote_io_r2 import HERE, RECORDS, T5, sha, transport


def main():
    inputs = RECORDS / "bound_inputs.json"
    wire = RECORDS / "build_142_wire.json"
    inputs_bytes, wire_bytes = inputs.read_bytes(), wire.read_bytes()
    bound = json.loads(inputs_bytes)
    source_data = json.loads(wire_bytes)
    if source_data["host"] != bound["source_host"]:
        raise ValueError("142 source capture names the wrong host")
    preflight = json.loads((RECORDS / "preflight_118.json").read_bytes())
    if not preflight["task_absent"] or preflight["selected"] is None:
        raise ValueError("118 preflight resource gate refused")
    captured = sha(wire)
    if captured not in (RECORDS / "read_build_142_ssh.txt").read_text(encoding="utf-8"):
        raise ValueError("142 captured source is unbound")
    helpers = {}
    for name, digest in bound["helpers"].items():
        path = T5 / "cl722_mtr_trial_dispatch" / name
        if sha(path) != digest:
            raise ValueError(f"Helper changed: {path}")
        helpers[name] = base64.b64encode(path.read_bytes()).decode("ascii")
    reading = HERE / "mtr_read_config.json"
    if sha(reading) != bound["settings_sha256"]:
        raise ValueError("Recovered settings changed")
    helpers[reading.name] = base64.b64encode(reading.read_bytes()).decode("ascii")
    script = HERE / "build_118.py"
    checksum = sha(script)
    body = base64.b64encode(script.read_bytes()).decode("ascii")
    print(f"PRE_RUN_SHA256 {script} {checksum}", flush=True)
    payload = json.dumps({"bound": bound, "source": source_data, "helpers": helpers, "wire_sha256": captured,
                          "input_sha256": sha(inputs)}, separators=(",", ":")).encode()
    code = f"import base64; exec(compile(base64.b64decode({body!r}), {script.name!r}, 'exec'))"
    transport().logged("118", ["python3", "-I", "-S", "-B", "-c", code], "build_118_ssh.txt",
                       payload, (script.name, checksum), stream=True)


if __name__ == "__main__":
    main()
