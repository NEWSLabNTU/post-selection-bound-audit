nvidia-smi --help >/dev/null 2>&1 || exit $?
set -eu
exec /mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python -IBS - <<'P12_READ_STATUS'
import ast, hashlib, json, os, re, socket, stat, zipfile
from pathlib import Path

plan = json.loads('{"release_sha256":"ea35adfc6ea7b55b39457f9058bdb6209ad05fbf2a1a69a5f29218ad9b7ede14","run_root":"/home/thsxw/cl436_womd_reader/formal_dev35_evo20/p12_ab_31f_run_20270101","site":"/home/thsxw/cl436_womd_reader/formal_dev35_evo20/p12_ab_31f_20270101"}')
site = Path(plan["site"])
run = Path(plan["run_root"])
bound = plan["release_sha256"]
seeds = (20261006, 20261007, 20261008)

def contained_file(path):
    if not os.path.lexists(path):
        return False
    s = path.lstat()
    if not stat.S_ISREG(s.st_mode) or s.st_uid != os.getuid() or path.resolve(strict=True) != path:
        raise ValueError("administrative_path")
    return True

def read_if(path):
    return path.read_bytes() if contained_file(path) else None

def object_if(path):
    data = read_if(path)
    return json.loads(data) if data else {}

def output_count(path):
    with zipfile.ZipFile(path) as archive:
        with archive.open("window_id.npy") as stream:
            signature = stream.read(8)
            if signature[:6] != b"\x93NUMPY" or signature[6] not in (1, 2, 3):
                raise ValueError("protected_count_header")
            width = 2 if signature[6] == 1 else 4
            header_size = int.from_bytes(stream.read(width), "little")
            if not 0 < header_size < 8192:
                raise ValueError("protected_count_header")
            shape = ast.literal_eval(stream.read(header_size).decode("latin1"))["shape"]
            if len(shape) != 1 or type(shape[0]) is not int:
                raise ValueError("protected_count_shape")
    return shape[0]

def latest_console_status():
    path = site / "capture/controller.out"
    data = read_if(path)
    if not data:
        return None
    for row in reversed(data.splitlines()):
        try:
            parsed = json.loads(row)
        except ValueError:
            continue
        if isinstance(parsed, dict) and set(parsed) == {"state", "seed", "category"}:
            category = parsed["category"]
            if category is not None and not re.fullmatch("[A-Za-z0-9_]{1,80}", str(category)):
                category = "bounded"
            return {"state": parsed["state"], "seed": parsed["seed"], "category": category}
    return None

if socket.gethostname() != "newslab-server-241":
    raise SystemExit(4)
admission = object_if(site / "control/ADMISSION.jsonl")
if admission and admission.get("release", {}).get("sha256") != bound:
    raise SystemExit(4)
run_files = run / "run"
phase = object_if(run_files / "STATUS.json").get("seeds", {})
signed_release = object_if(run_files / "RELEASE.json")
exit_data = read_if(site / "audit/reader.exit")
rc = int(exit_data) if exit_data and exit_data.strip() else None
report = {"admitted": bool(admission), "supervisor_pid": admission.get("supervisor_pid"),
          "release_record_matches": signed_release.get("release_sha256") == bound if signed_release else None,
          "seeds": {}, "reader_exit": rc}
for seed in seeds:
    key = str(seed)
    access_path = run_files / f"ACCESS_{seed}.jsonl"
    access = object_if(access_path)
    record = {"state": phase.get(key, {}).get("state"), "access_created": contained_file(access_path)}
    if access:
        record.update(access_bound=(access.get("seed") == seed and access.get("attempt") == 1 and
                      access.get("source_identity", {}).get("release_sha256") == bound),
                      access_time=access.get("time"))
    history = read_if(site / "history" / f"{seed}.jsonl")
    if history:
        for line in history.splitlines():
            try:
                event = json.loads(line)
            except ValueError:
                continue
            if event.get("event") == "entry":
                record["reader_pid"] = event.get("pid")
            elif event.get("event") == "exit":
                record["exit_code"] = event.get("exit_code")
                record["exit_category"] = event.get("category")
    report["seeds"][key] = record
if rc is not None:
    report["console_terminal"] = latest_console_status()
    stop = object_if(run_files / "STOP.json")
    report["stop"] = {k: stop[k] for k in ("stage", "category") if k in stop}
    summary = run / "mechanism/AutoBot/SECOND_USE_31F_SUMMARY.json"
    report["summary_exists"] = contained_file(summary)
    if rc == 0:
        for seed in seeds:
            file = run / f"mechanism/AutoBot/seed/{seed}/SECOND_USE_31F.npz"
            report["seeds"][str(seed)]["windows"] = output_count(file) if contained_file(file) else None
        if report["summary_exists"]:
            data = object_if(summary)
            report["common_summary_exists"] = isinstance(data.get("primary", {}).get("common"), dict)
        trusted_release = object_if(site / "bindings/RELEASE.json")
        report["pre_screen_windows"] = len(trusted_release.get("locators", {}))
print(json.dumps(report, sort_keys=True))
P12_READ_STATUS
