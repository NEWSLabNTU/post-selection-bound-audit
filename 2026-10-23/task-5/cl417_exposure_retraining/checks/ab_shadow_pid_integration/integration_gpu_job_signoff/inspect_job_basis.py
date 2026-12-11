import base64
import hashlib
import json
from pathlib import Path
import re

T5 = Path.cwd()
START = T5 / "cl613_cl417_cl612_gate/codex_repair_20261124/package_final/scripts/00000000_04_00.0/cl417-mx-s20261007-v3/start_241.sh"
START_SHA = "06ecde0dd250890df2f48910a9ce98534f0616edb0d1236d271dbdcc4926356b"
DIGESTS = {
    "job.json": "c049bf78e6c1e06098c3c09c46ca762d41f5a5d52c8132d23c4dfda991c54376",
    "job_payload.json": "0222e45b45b7b4171eabe550bd67e3d4eeefb632d48b275071b962ce046d79f4",
}

def sha(data):
    return hashlib.sha256(data).hexdigest()


def job_shapes():
    text = START.read_bytes()
    if sha(text) != START_SHA:
        raise ValueError("v5r3 wrapper digest differs")
    docs = []
    for name, expected in DIGESTS.items():
        start = re.escape(f'''base64 -d > "$DDIR/job/{name}" <<'B64_EOF'\n'''.encode())
        rows = re.findall(start + rb"([A-Za-z0-9+/=\r\n]+)\nB64_EOF(?:\r?\n|$)", text.replace(b"\r\n", b"\n"))
        if len(rows) != 1:
            raise ValueError(f"expected one embedded job role: {name}")
        raw = base64.b64decode(b"".join(rows[0].splitlines()), validate=True)
        if sha(raw) != expected:
            raise ValueError(f"unexpected embedded job digest: {name}")
        docs.append(json.loads(raw))
    return docs


if __name__ == "__main__":
    job, p = job_shapes()
    settings = dict(job_keys=sorted(job), payload_keys=sorted(p),
                    common_keys=sorted(p["common"]), run_keys=sorted(p["runs"][0]),
                    template_keys=sorted(p["template"]),
                    template_field_keys=sorted(p["template"]["fields"]),
                    run_parameter_values={k: v for k, v in p["runs"][0].items()
                                          if k in ("accelerator", "devices", "env", "mode", "reservation")},
                    common_parameter_values={k: v for k, v in p["common"].items()
                                             if k in ("learning_rate", "seed", "data_order_seed", "load_num_workers",
                                                      "gpu_allocator_limit_mib", "max_epochs", "local_budget",
                                                      "required_process_env", "approved_environment_exceptions",
                                                      "cpu_numerics_env", "approved_environment_exceptions",
                                                      "run_phase", "method", "checkpoint_monitor") or k.startswith("budget")},
                    path_roles={k: v for k, v in p["common"].items()
                                if k in ("unitraj_root", "source_root", "interpreter_path", "site_pth_bindings",
                                         "bound_source_sha256", "upstream_config_yaml", "method_yaml")},
                    step_keys=sorted(p["steps"][0]), caps=p["caps"], wait=p["wait"],
                    decisions=p["decisions"], target_epochs=p["target_epochs"], corun=p["corun"],
                    batch=p["batch"], revision=p["entry_revision"])
    print(json.dumps(settings, indent=2, sort_keys=True))
