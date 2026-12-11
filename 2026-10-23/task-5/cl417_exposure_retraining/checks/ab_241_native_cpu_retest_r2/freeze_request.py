"""Prepare the one authorized request and verify its complete local package."""
import hashlib
import json
import re
import shlex
from pathlib import Path


HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]
PROVENANCE = HERE.parent / "ab_241_dependency_provenance"
FIRST = HERE.parent / "ab_241_native_cpu_preflight"
RECORDS = HERE / "records"
RULING = "RULING_CL417_241_NATIVE_CPU_RETEST_r2.md"
RULING_SHA = "64d4532d8a24d78bcb2d04da3f5cbfa050ebf5375e3c878303c85b86a58c78c5"
PINS = {
    ROOT / RULING: RULING_SHA,
    ROOT / ("CLAIMS_" + RULING.replace(".md", ".txt")): "06766fc7ab3768a2e4af3cc331a0c2e5890a804766f92c36c3fb71a9f8033c75",
    ROOT / "cl635_skills_release_active" / "DISPATCH_CHECK_DISCIPLINE_v4.md": "32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd",
    PROVENANCE / "REPORT_CL417_241_DEPENDENCY_PROVENANCE.md": "800da57159281f940c4e2e211d6d6ed05a9f96e59cd13027a10b2ca8fe2be555",
    PROVENANCE / "PLAN_NEXT_CL417_NATIVE_CPU_REVIEW.md": "c7d6da9583fbe8e41ae9b698878051436d1132f716d98d0b5da540f48798f0ca",
    PROVENANCE / "NEXT_CPU_PROBE_DRAFT.py": "3d5017eb2f5ddce77c9b992f7a6bed40b47993729cf9d39b005b4aa66fa4f676",
    PROVENANCE / "NEXT_CPU_INPUT_DRAFT.json": "83b4874bd055f625d1788a24280428aa53461f22f55a7733467a81373632af08",
    ROOT / "cl131_post_seed2_tools/phase_b/ssh_log/2842_10.4.42.241/stdout.txt": "29c07a6fdeb433c92881146f1fff832baf0ca77d986393a80c8c610dac8d7588",
    ROOT / "cl131_post_seed2_tools/phase_b/ssh_log.py": "a921bbcccfaa8e6647291d72f8651666ff7786c9a075389d73f832d0a3abe3a2",
    FIRST / "run_241_frozen.sh": "df516bd7c467b0c99da595c0bfab7837c93fd36e981bf00eede190f73c85b8e1",
    FIRST / "records/bundle_sha.json": "5fbd197bb3c72f05e3811243bdb9f4afc3babebc143dd719d1a3fe0470b34273",
}
HELPERS = ("entry_route.py", "entry_environment.py", "entry_site.py", "fixture_recipe.py",
           "entry_samples.py", "entry_determinism.py", "entry_lr_adapter.py")
MEMBER = re.compile(r"(?ms)^cat > \"\$R/([^\"]+)\" <<'CPU_EOF'\n(.*?)^CPU_EOF\n")
DENY = re.compile(r"\b(sudo|su|kill|pkill|killall|reboot|shutdown|systemctl|nvidia-smi\s+-(r|pm|c|lgc|pl)|nvidia-cuda-mps)\b")
REMOVE = re.compile(r"\brm\s+[^;&|\n]*")


def sha(raw):
    return hashlib.sha256(raw).hexdigest()


def check(label, observed, expected):
    print(json.dumps({"check": label, "observed": observed, "expected": expected}, sort_keys=True), flush=True)
    if observed != expected:
        raise ValueError(label)


def write_new(path, data):
    with path.open("xb") as handle:
        handle.write(data)


def as_json(value):
    return (json.dumps(value, sort_keys=True, indent=2) + "\n").encode()


def prepare():
    assets = {}
    for path, expected in PINS.items():
        raw = path.read_bytes()
        check(path.name + " SHA", sha(raw), expected)
        assets[path] = raw
    receipt = assets[ROOT / ("CLAIMS_" + RULING.replace(".md", ".txt"))].decode().splitlines()
    check("authority receipt", receipt[-1], "RESULT: PASS")
    check("authority recorded SHA", receipt[1], "draft sha256 after fill: " + RULING_SHA)

    prior_request = assets[FIRST / "run_241_frozen.sh"].decode()
    old_members = {name: data.encode() for name, data in MEMBER.findall(prior_request)}
    previous = json.loads(assets[FIRST / "records/bundle_sha.json"])["remote_file_sha256"]
    files = {}
    for name in HELPERS:
        data = old_members[name]
        check("exact archived helper " + name, sha(data), previous[name])
        files[name] = data

    draft = json.loads(assets[PROVENANCE / "NEXT_CPU_INPUT_DRAFT.json"])
    check("initial authority", draft["authority"], None)
    authority = {"path": "D:/Codex/2026-10-23/task-5/" + RULING, "sha256": RULING_SHA}
    effective = {**draft, "authority": authority}
    diff = {key: {"draft": draft.get(key), "effective": effective.get(key)}
            for key in draft.keys() | effective.keys() if draft.get(key) != effective.get(key)}
    check("only input difference", diff, {"authority": {"draft": None, "effective": authority}})
    check("CPU probe argv", effective["process"]["argv_flags"], ["-B"])
    check("source search path order", effective["process"]["env"]["PYTHONPATH"],
          "/mnt/evo/thsxw/unitraj_av2_v1/repos/MetaDrive:/mnt/evo/thsxw/unitraj_av2_v1/repos/ScenarioNet")
    check("CPU fixture size and seed", [effective["fixture"][name] for name in ("examples", "batch", "workers", "seed")],
          [512, 128, 4, 20261007])
    files["input.json"] = as_json(effective)
    files["native_probe.py"] = assets[PROVENANCE / "NEXT_CPU_PROBE_DRAFT.py"]
    files["site_precheck.py"] = (HERE / "site_precheck.py").read_bytes()
    for name, raw in files.items():
        check(name + " LF and terminal newline", b"\r" not in raw and raw.endswith(b"\n"), True)
        if name.endswith(".py"):
            compile(raw, name, "exec")
    sums = "".join(f"{sha(raw)}  {name}\n" for name, raw in sorted(files.items()))
    package = {**files, "SHA256SUMS": sums.encode()}
    heredocs = "".join(f"cat > \"$R/{name}\" <<'CPU_EOF'\n{raw.decode()}CPU_EOF\n"
                       for name, raw in package.items())
    template = (HERE / "run_template_241.sh").read_text(encoding="utf-8")
    env = " ".join(f"{key}={shlex.quote(value)}" for key, value in sorted(effective["process"]["env"].items()))
    request = template.replace("# INSERT_FROZEN_PACKAGE\n", heredocs).replace("@PROCESS_ENV@", env)
    check("embedded file names", list(dict(MEMBER.findall(request))), list(package))
    for name, body in MEMBER.findall(request):
        check("actual request member " + name, sha(body.encode()), sha(package[name]))
    check("SSH guard fields", [bool(DENY.search(request)), bool(REMOVE.search(request))], [False, False])
    check("request markers", ["# INSERT_FROZEN_PACKAGE" in request, "@PROCESS_ENV@" in request], [False, False])
    cmdline = [
        '/usr/bin/timeout 110s /bin/sh',
        '"$1" -I -B -S "$2/site_precheck.py"',
        'exec "$1" -B "$2/native_probe.py"',
    ]
    positions = [request.rfind(statement) for statement in cmdline]
    check("ordered one pre-site and one probe invocation", min(positions) >= 0 and positions == sorted(positions), True)
    static = {
        "host": "10.4.42.241",
        "account": "thsxw",
        "uid": 1000090,
        "workspace": "/home/thsxw/cl417_exposure/ab_cpu_retest_241_r2",
        "workspace_identity": "cpu_supervisor.txt",
        "workspace_exit_receipt": "cpu_exit_status.txt",
        "timeout_remote_seconds": 110,
        "timeout_wrapper_seconds": 135,
        "authority_delta": diff,
        "complete_request_sha256": sha(request.encode()),
        "source_sha256": {path.relative_to(ROOT).as_posix(): digest for path, digest in PINS.items()},
        "file_sha256": {name: sha(data) for name, data in package.items()},
        "template_sha256": sha((HERE / "run_template_241.sh").read_bytes()),
        "builder_sha256": sha(Path(__file__).read_bytes()),
        "execution_plan_sha256": sha((HERE / "RUN_PLAN_241_NATIVE_CPU_RETEST_R2.md").read_bytes()),
    }
    write_new(HERE / "input_241_cpu_effective.json", files["input.json"])
    write_new(HERE / "run_241_cpu_retest_frozen.sh", request.encode())
    write_new(RECORDS / "before_send.json", as_json(static))
    print(json.dumps(static, sort_keys=True), flush=True)


if __name__ == "__main__":
    prepare()
