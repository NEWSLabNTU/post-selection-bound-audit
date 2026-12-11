"""Derive only local review files from the named and hashed candidate/reference bytes."""
import ast
import difflib
import hashlib
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent
T5 = ROOT.parents[2]
OLD = ROOT.parent / "ab_site_loader_bindings"
CANDIDATE = T5 / "cl613_cl417_cl612_gate/codex_repair_20261124"
BUS = "00000000_04_00.0"
START = CANDIDATE / "package_final/scripts" / BUS / "cl417-mx-s20261007-v3/start_241.sh"
WATCHER = CANDIDATE / "watch_241_v5r3.py"
PINS = {"start_241.sh": "06ecde0dd250890df2f48910a9ce98534f0616edb0d1236d271dbdcc4926356b",
        "watch_241_v5r3.py": "9b5b5a5a4c3751f9eefc0d03d6dfea362080398f7418a249c090bc683064c3e5"}


def sha(data):
    return hashlib.sha256(data).hexdigest()


def read(path, expected):
    raw = path.read_bytes()
    actual = sha(raw)
    print(f"PIN {path.name} observed={actual} expected={expected}")
    if actual != expected:
        raise ValueError(f"source mismatch: {path}")
    return raw.decode().replace("\r\n", "\n")


def once(data, before, after):
    if data.count(before) != 1:
        raise ValueError(f"expected exactly one occurrence: {before!r}")
    return data.replace(before, after, 1)


def write(path, value):
    data = value.encode()
    if path.suffix == ".py":
        ast.parse(data, filename=path.name)
    with path.open("xb") as f:
        f.write(data)
    print(f"ARTIFACT {path.name} {len(data)} {sha(data)}")


def diff(oldname, newname, before, after):
    return "".join(difflib.unified_diff(before.splitlines(True), after.splitlines(True),
                                        fromfile=oldname, tofile=newname))


def main():
    out = ROOT / "shadow"
    out.mkdir()
    inventory = read(OLD / "bundle_inventory.json",
                     "043cb68852e5e3493008e389cbfc22d2d489c6b2305f92a123dd0627f4022207")
    indexed = {row["path"]: row["sha256"] for row in json.loads(inventory)["files"]}

    common = read(OLD / "shadow/lab_common.py", indexed["shadow/lab_common.py"])
    shared = once(common, 'Path("/lab/cl417-ab")', 'Path("/home/thsxw/cl417_exposure/ab_shadow")')
    shared = once(shared, '"APPROVED_LAB_ONLY"', '"APPROVED_SHARED_241_LAB_ONLY"')
    write(out / "shared_common.py", shared)

    launch = read(OLD / "shadow/start_shadow.py", indexed["shadow/start_shadow.py"])
    updated = once(launch, "import sys\n", "import sys\nimport time\n")
    updated = once(updated, "from lab_common import", "from shared_common import")
    updated = once(updated, '    if who != (site["host"], site["account"]):',
                   '    if who != ("newslab-server-241", "thsxw") or who != (site["host"], site["account"]) or os.geteuid() != site["uid"]:')
    updated = once(updated, '    runtime = confined(root, "runtime")',
                   '    runtime = confined(root, "mx_shadow")')
    old_slot = updated[updated.index('    begin = dt.datetime.fromisoformat'):updated.index('    command = lock["start_sequence"]')]
    updated = once(updated, old_slot, '''    run_limit = lock["run_limit_seconds"]
    if type(run_limit) is not int or not 0 < run_limit <= 2580:
        raise ValueError("one-attempt action budget exceeds 43 minutes before exit reserve")
''')
    anchor = '    receipt = confined(root, "records/attempt_started.json", exists=False)\n'
    updated = once(updated, anchor, '''    pins = lock["bundle_file_sha256"]
    required = {"control/verify_deploy.py", "control/code_pins.json", "control/deploy_inputs.json",
                "control/watcher/watch_shared.py", "control/watcher/SCRIPT_SHA256.json",
                "control/watcher/scripts/00000000_04_00.0/" + lock["attempt_id"] + "/start_241.sh"}
    if set(pins) != required:
        raise ValueError("exact shadow input and executable identities are required")
    for relative, want in pins.items():
        if digest(exact_bytes(confined(root, relative), 16 * 1024 * 1024)) != want:
            raise ValueError(f"bundle pin mismatch: {relative}")
    relative_start = "00000000_04_00.0/" + lock["attempt_id"] + "/start_241.sh"
    table = json.loads(exact_bytes(confined(root, "control/watcher/SCRIPT_SHA256.json"), 1024 * 1024))
    if table != {relative_start: pins["control/watcher/scripts/" + relative_start]}:
        raise ValueError("watcher table must bind only the approved shadow start")
    env = dict(env, CL417_SHADOW_ROOT=str(root),
               CL417_SHADOW_DEPLOY_SHA256=pins["control/deploy_inputs.json"],
               CL417_SHADOW_CODE_PINS_SHA256=pins["control/code_pins.json"])
    started_ns = time.monotonic_ns()
    now = dt.datetime.now(dt.timezone.utc)
''' + anchor)
    updated = once(updated, '"site": site["host"], "uid": os.geteuid(), "utc": now.isoformat()})',
                   '"site": site["host"], "uid": os.geteuid(), "utc": now.isoformat(),\n                        "started_monotonic_ns": started_ns, "run_limit_seconds": run_limit, "exit_reserve_seconds": 120})')
    updated = once(updated, 'timeout=run_limit, check=False)',
                   'timeout=max(0.001, run_limit - (time.monotonic_ns() - started_ns) / 1e9), check=False)')
    write(out / "start_shared.py", updated)
    write(out / "launcher.diff", diff("start_shadow.py", "start_shared.py", launch, updated))

    observe = read(OLD / "shadow/observe_native.py", indexed["shadow/observe_native.py"])
    observer = once(observe, "from lab_common import", "from shared_common import")
    observer = observer.replace('"deploy/job/', '"mx_shadow/code/job/').replace('"runtime/"', '"mx_shadow/runtime/"')
    observer = once(observer, '"deploy/job_formal_local.py"', '"mx_shadow/code/job_formal_local.py"')
    observer = once(observer, '"deploy/train_entry.py"', '"mx_shadow/code/train_entry.py"')
    write(out / "observe_shared.py", observer)
    judge = read(OLD / "shadow/check_native.py", indexed["shadow/check_native.py"])
    write(out / "check_shared.py", once(judge, "from lab_common import", "from shared_common import"))
    write(out / "observer.diff", diff("observe_native.py", "observe_shared.py", observe, observer))

    watch = read(WATCHER, PINS[WATCHER.name])
    variant = once(watch, 'W = sys.argv[1]', '''W = os.path.abspath(sys.argv[1])
H = os.path.dirname(os.path.dirname(W))
ATTEMPT = os.path.basename(H)
if (W != os.path.join(H, 'control', 'watcher')
        or os.path.realpath(H) != H
        or os.path.dirname(H) != '/home/thsxw/cl417_exposure/ab_shadow'
        or ATTEMPT != os.environ.get('CL417_SHADOW_ATTEMPT')
        or not re.fullmatch(r'cl417-ab-rehearsal-[a-z0-9-]+', ATTEMPT)):
    raise SystemExit('STOP: unbound shadow watcher root')''')
    variant = once(variant, "SCRIPTS = '/home/thsxw/cl417_exposure/ctl/watch5'", "SCRIPTS = W")
    variant = once(variant, "ARM_DIR = {'mx': 'mx_r3', 'my': 'my_r3'}", "ARM_DIR = {'mx': 'mx_shadow'}")
    variant = once(variant, "GATE_DIR = {'mx': 'mx_r2', 'my': 'mx_r3'}", "GATE_DIR = {'mx': 'shadow_predecessor'}")
    variant = once(variant, "H = '/home/thsxw/cl417_exposure'\n", "")
    variant = once(variant, "TAGS = {'mx': (), 'my': ('b2', 'b3')}", "TAGS = {'mx': ()}")
    variant = once(variant, "STATE = {'mx': {'phase': 'waiting_gate'}, 'my': {'phase': 'waiting_mx_v3'}}",
                   "STATE = {'mx': {'phase': 'waiting_gate'}}")
    line = next(line for line in variant.splitlines() if line.startswith("    return ['cl417-%s-smoke"))
    variant = once(variant, line, "    return [ATTEMPT]")
    variant = once(variant, "    run_id = 'cl417-%s-s20261007-%s' % (arm, VERSION)", "    run_id = run_ids(arm)[0]")
    if variant.count("for arm in ('mx', 'my'):") != 2:
        raise ValueError("unexpected candidate arm loop count")
    variant = variant.replace("for arm in ('mx', 'my'):", "for arm in ('mx',):")
    begin = variant.index("        print('dry v5:")
    end = variant.index("        return\n", begin)
    variant = variant[:begin] + "        print('shadow W5 dry: mx only; synthetic predecessor and shadow release')\n" + variant[end:]
    variant = once(variant, "log(event='watch_end', my=STATE['my'].get('phase'))",
                   "log(event='watch_end', mx=STATE['mx'].get('phase'))")
    write(out / "watch_shared.py", variant)
    write(out / "watcher.diff", diff(WATCHER.name, "watch_shared.py", watch, variant))

    start = read(START, PINS[START.name])
    prefix = start[:start.index('echo "=== 4 formal H5 size')]
    adapted = once(prefix, prefix.splitlines()[1], "# CL417 shared GPU1, shadow only. Staged; separate approval required.")
    adapted = once(adapted, "P=/mnt/evo/thsxw/unitraj_av2_v1\n", '''ROOT=$CL417_SHADOW_ROOT
[[ "$ROOT" == "/home/thsxw/cl417_exposure/ab_shadow/$CL417_SHADOW_ATTEMPT" &&
   "$CL417_SHADOW_ATTEMPT" =~ ^cl417-ab-rehearsal-[a-z0-9-]+$ ]] || { echo "STOP: shadow root"; exit 3; }
''')
    for old, new in (("DDIR=/home/thsxw/cl417_exposure/mx_r3/code", 'DDIR="$ROOT/mx_shadow/code"'),
                     ("WD=/home/thsxw/cl417_exposure/mx_r3/runtime", 'WD="$ROOT/mx_shadow/runtime"'),
                     ("INPUTS=/home/thsxw/cl417_exposure/mx_r3/inputs", 'INPUTS="$ROOT/inputs"'),
                     ("SPACE_PATH=/home/thsxw", 'SPACE_PATH="$ROOT/mx_shadow"')):
        adapted = once(adapted, old, new)
    write(out / "start_gate.diff", diff("candidate gate", "shadow gate", prefix, adapted))
    separator = 'echo "=== 8 start the job, detached'
    tail = start[start.index(separator):]
    for expected, variable in (("0222e45b45b7b4171eabe550bd67e3d4eeefb632d48b275071b962ce046d79f4", '"$PAYLOAD_SHA"'),
                               ("c049bf78e6c1e06098c3c09c46ca762d41f5a5d52c8132d23c4dfda991c54376", '"$JOB_SHA"')):
        tail = once(tail, expected, variable)
    adapted += '''echo "=== 4-7 bound synthetic inputs and verified deployment"
pins=$("$PY" -I -B "$ROOT/control/verify_deploy.py" "$ROOT" "$SNAP") || { echo "STOP: shadow input/deployment binding"; exit 3; }
read -r PAYLOAD_SHA JOB_SHA <<< "$pins"
[[ "$PAYLOAD_SHA" =~ ^[0-9a-f]{64}$ && "$JOB_SHA" =~ ^[0-9a-f]{64}$ ]] || { echo "STOP: missing shadow job digests"; exit 3; }
'''
    write(out / "start_241.sh", adapted + tail)
    block = re.search(r"(?ms)^DEPLOY_WANT=\$\(cat <<'SHA_EOF'\n(.*?)^SHA_EOF$", start)[1]
    code_pins = dict(line.split()[::-1] for line in block.splitlines() if line.endswith(".py"))
    if len(code_pins) != 14:
        raise ValueError("unexpected count of candidate program bytes")
    write(out / "code_pins.json", json.dumps(code_pins, sort_keys=True, indent=2) + "\n")


if __name__ == "__main__":
    main()
