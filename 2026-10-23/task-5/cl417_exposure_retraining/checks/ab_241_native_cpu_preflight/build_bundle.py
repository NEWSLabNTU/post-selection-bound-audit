"""Freeze only the source excerpts, synthetic input recipe and read-only checks."""
import ast
import base64
import hashlib
import json
import re
from pathlib import Path


HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]
SOURCE = "cl417_exposure_retraining/entry_rev11_cl612_r3/src/"
CHECKS = "cl417_exposure_retraining/checks/"
START = (
    "cl613_cl417_cl612_gate/codex_repair_20261124/package_final/scripts/"
    "00000000_04_00.0/cl417-mx-s20261007-v3/start_241.sh"
)
PINS = {
    START: "06ecde0dd250890df2f48910a9ce98534f0616edb0d1236d271dbdcc4926356b",
    SOURCE + "train_entry.py": "c67875a05117c72e4c4f9bf57bcddf7272551c1ba300ddd64da2b4037c0fcd25",
    SOURCE + "entry_launcher.py": "efbefcc96cc3aa4ac6a0834f7d5eca55dd4a7da724d95f37bcd3b7636a403884",
    SOURCE + "entry_env.py": "9f2eff168408ab4be7d8c76fc34fa4ae418d4111f2946de1a64ff5c5f686c5e9",
    SOURCE + "entry_lr_adapter.py": "eff4a9e86df9388795025dac05560312797f2cf0de7dfcf99b7d625f79c61ba0",
    SOURCE + "entry_samples.py": "3b6f8a8be796f92ccdb57363304297701caf8f6413ec1d8394a13daf80a788cd",
    SOURCE + "entry_determinism.py": "62a54dc1960694a686407b3afe1a95d06b3d95ddeaae0b56e3bd4389ddb0ca5e",
    CHECKS + "ab_site_loader_bindings/cpu_probe.py": "14f05dd7730e410d5b1356b2331c73090b9649bef950649cfc530300f8ad4c2f",
    CHECKS + "ab_site_loader_bindings/cpu_cases.json": "290cdaee6d799576a1a9ce180f3d7ebdd4beddc886ad487ebe7c0f5d41a2de2f",
    CHECKS + "ab_shared_gpu_bindings/linux_four_cases.json": "24e11c64bc5b0943fb57e0da0728d43ef428026d6d39fa995ec9e066c618100a",
}


def digest(raw):
    return hashlib.sha256(raw).hexdigest()


def checked(path):
    raw = (ROOT / path).read_bytes()
    if digest(raw) != PINS[path]:
        raise ValueError(f"changed source: {path}")
    return raw


def excerpt(raw, names):
    source = raw.decode("utf-8").replace("\r\n", "\n")
    lines = source.splitlines()
    selected = {}
    for node in ast.parse(source).body:
        if isinstance(node, (ast.ClassDef, ast.FunctionDef)):
            key = node.name
        elif isinstance(node, ast.Assign) and isinstance(node.targets[0], ast.Name):
            key = node.targets[0].id
        elif isinstance(node, ast.Assign) and isinstance(node.targets[0], ast.Tuple):
            key = node.targets[0].elts[0].id
        else:
            continue
        if key in names:
            selected[key] = "\n".join(lines[node.lineno - 1:node.end_lineno])
    if set(selected) != set(names):
        raise ValueError(f"missing excerpt: {set(names) - set(selected)}")
    return "\n\n\n".join(selected.values()) + "\n"


def prepare():
    candidate = checked(START)
    encoded = re.search(rb"(?ms)job/job_payload\.json\" <<'B64_EOF'\r?\n(.*?)^B64_EOF", candidate)[1]
    payload = base64.b64decode(b"".join(encoded.split()), validate=True)
    if digest(payload) != "0222e45b45b7b4171eabe550bd67e3d4eeefb632d48b275071b962ce046d79f4":
        raise ValueError("payload pin")
    values = json.loads(payload)["common"]
    contract = {key: values[key] for key in (
        "unitraj_root", "bound_source_sha256", "multistep_lr_adapter", "site_pth_bindings"
    )}
    original = json.loads(checked(CHECKS + "ab_site_loader_bindings/cpu_cases.json"))
    limits = json.loads(checked(CHECKS + "ab_shared_gpu_bindings/linux_four_cases.json"))
    spec = {key: original[key] for key in ("seed", "train_shuffle", "drop_last", "schema_sample")}
    spec.update(examples=limits["examples"], batch=limits["batch_size"], workers=limits["worker_count"])
    if (spec["seed"], spec["batch"], spec["train_shuffle"], spec["drop_last"]) != (
        values["data_order_seed"], json.loads(payload)["batch"], values["train_shuffle"], values["drop_last"]
    ) or not values["use_cache"]:
        raise ValueError("candidate differs from fixture data contract")
    files = {
        "input.json": (json.dumps({"contract": contract, "fixture": spec}, sort_keys=True, indent=2) + "\n").encode(),
        "entry_route.py": excerpt(checked(SOURCE + "train_entry.py"), {
            "BASE_DATASET_SHA256", "AUTOBOT_MODEL_NAME", "ROUTE_PACKAGES", "BYPASSED_INIT_SHA256",
            "AUTOBOT_CHAIN_FILES", "EXIT_CONFIG", "Refused", "Runtime", "only_autobot",
            "check_route_sources", "install_route_packages", "check_route_modules", "load_autobot_route",
            "load_runtime", "check_bound_sources", "per_device_batch", "build_loader",
        }).encode(),
        "entry_environment.py": excerpt(checked(SOURCE + "entry_env.py"), {
            "_inside", "_really_inside", "_search_path", "_same_directory",
            "package_path_problem", "unitraj_package_problem",
        }).encode(),
        "entry_site.py": excerpt(checked(SOURCE + "entry_launcher.py"), {
            "ACCEPTED_PTH", "LaunchRefused", "sha256_file", "check_pth",
        }).encode(),
        "fixture_recipe.py": excerpt(checked(CHECKS + "ab_site_loader_bindings/cpu_probe.py"), {
            "sha", "digest_file", "canonical", "equal", "write_new", "create_fixture", "fixture_manifests",
        }).encode(),
    }
    for name in ("entry_samples.py", "entry_determinism.py", "entry_lr_adapter.py"):
        files[name] = checked(SOURCE + name)
    files["native_probe.py"] = (HERE / "native_probe.py").read_bytes().replace(b"\r\n", b"\n")
    for name, raw in files.items():
        if name.endswith(".py"):
            compile(raw, name, "exec")
    template = (HERE / "write_run_241.sh").read_text(encoding="utf-8")
    heredocs = []
    for name, raw in files.items():
        readable = raw.decode("utf-8").replace("\r\n", "\n")
        if "\nCPU_EOF\n" in readable or not readable.endswith("\n"):
            raise ValueError(f"invalid package member: {name}")
        files[name] = readable.encode()
        heredocs.append(f'cat > "$R/{name}" <<\'CPU_EOF\'\n{readable}CPU_EOF\n')
    sums = "".join(f"{digest(raw)}  {name}\n" for name, raw in files.items())
    heredocs.append("cat > \"$R/SHA256SUMS\" <<'CPU_EOF'\n" + sums + "CPU_EOF\n")
    request = template.replace("# INSERT_FROZEN_PACKAGE\n", "".join(heredocs)).encode()
    guarded = rb"\b(sudo|su|kill|pkill|killall|reboot|shutdown|systemctl|nvidia-smi\s+-(r|pm|c|lgc|pl)|nvidia-cuda-mps)\b"
    if re.search(guarded, request, re.I):
        raise ValueError("SSH wrapper guard conflicts with the package")
    record = {"local_source_sha256": PINS, "remote_file_sha256": {n: digest(r) for n, r in files.items()},
              "manifest_sha256": digest(sums.encode()), "request_sha256": digest(request)}
    (HERE / "records" / "cpu_input.json").write_bytes(files["input.json"])
    (HERE / "records" / "bundle_sha.json").write_bytes((json.dumps(record, indent=2) + "\n").encode())
    (HERE / "run_241_frozen.sh").write_bytes(request)


if __name__ == "__main__":
    prepare()
