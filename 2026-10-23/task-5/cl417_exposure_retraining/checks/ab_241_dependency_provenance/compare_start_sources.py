"""Compare only entry programs and the dependency fields of the bound start payloads."""
import base64
import hashlib
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
STARTS = {
    "v2": ("cl417_exposure_retraining/launch/out_r2/241/00000000_04_00.0/cl417-mx-s20261007-v2/start_241.sh",
           "152f35991664a0a9319e4b0ae5753377777d62d9c7dda6d93f995a6cb508126e"),
    "v3": ("cl613_cl417_cl612_gate/codex_repair_20261124/package_final/scripts/00000000_04_00.0/cl417-mx-s20261007-v3/start_241.sh",
           "06ecde0dd250890df2f48910a9ce98534f0616edb0d1236d271dbdcc4926356b"),
}
FILES = ("entry_launcher.py", "entry_env.py", "train_entry.py", "job_formal_local.py", "job/job_payload.json")
FIELDS = ("unitraj_root", "site_pth_bindings", "bound_import_sha256", "bound_source_sha256",
          "approved_import_exceptions", "h5_path_map", "multistep_lr_adapter")
CODE_LOOKUP = re.compile(
    r"^\s*(?:def (?:build|start|apply_env|check_pth|import_report|load_runtime|load_autobot_route|run_config|run_inner|write_run_record)\(|"
    r"INTERPRETER_ARGS |KEY_MODULES |PTH_MODULES |.*(?:sys\.path|execve\(|Popen\(argv|entry_launcher\.py|run_record\.json|"
    r"child_env|unitraj_root|start_new_session|report_of\(|run_dir =|import_report\(|output =|run_id =|no_site|PYTHONPATH|"
    r"site_pth|bound_import_sha256|APPROVED_IMPORT|read_only_input))"
)


def emit(name, **fields):
    print(json.dumps({"item": name, **fields}, sort_keys=True))


def compare(name, got, want):
    emit(name, observed=got, expected=want, match=got == want)
    if got != want:
        raise ValueError(name)


def sha(raw):
    return hashlib.sha256(raw).hexdigest()


def load(label, path, expected):
    raw = (ROOT / path).read_bytes()
    compare(label + " start script digest", sha(raw), expected)
    script = raw.decode("utf-8")
    members = {}
    for name in FILES:
        escaped = re.escape(name)
        encoded = re.search(r"(?ms)^base64 -d > \"\$DDIR/" + escaped + r"\" <<'B64_EOF'\r?\n(.*?)^B64_EOF", script)[1]
        content = base64.b64decode("".join(encoded.split()), validate=True)
        bound_sha = re.search(r"(?m)^([a-f0-9]{64})  " + escaped + r"\r?$", script)[1]
        compare(label + " " + name, sha(content), bound_sha)
        members[name] = content
    payload = json.loads(members["job/job_payload.json"])
    common = payload["common"]
    emit(label + " launch shell", statements=[line for line in script.splitlines()
         if line.startswith(("PY=", "DDIR=", "WD=", "nohup "))])
    emit(label + " dependency config", interpreter=payload.get("interpreter"), common_keys=sorted(common),
         values={field: common[field] for field in FIELDS if field in common},
         runtime_fields={field: common[field] for field in common if "env" in field or "exception" in field})
    for name, raw in members.items():
        if name.endswith(".py"):
            lines = raw.decode().splitlines()
            emit(label + " " + name + " identity code", lines=[
                [n, line] for n, line in enumerate(lines, 1) if CODE_LOOKUP.search(line)])
    return members, common


def main():
    v2, old = load("v2", *STARTS["v2"])
    v3, candidate = load("v3", *STARTS["v3"])
    emit("dependency config equality", result={field: old.get(field) == candidate.get(field) for field in FIELDS})
    emit("embedded program equality", result={name: v2[name] == v3[name] for name in FILES})


if __name__ == "__main__":
    main()
