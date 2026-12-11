"""Check the exact local payload and classify the one saved 241 preflight receipt."""
import hashlib
import json
from pathlib import Path, PurePosixPath
import re
import sys

SITE = Path(__file__).resolve().parent
PREP = SITE.parent / "cl770_recovery_target_prep_01"
LOG = SITE.parents[1] / "cl131_post_seed2_tools/phase_b/ssh_log"
MANIFEST = "1ba8b93c0da00256d79c5a287e2a311758d62c7f8ee4bb9ff72ed74f1618ab31"


def sha(raw):
    return hashlib.sha256(raw).hexdigest()


def verify(condition, observation, expected):
    print(f"observed={observation} expected={expected}", flush=True)
    if not condition:
        raise SystemExit(2)


def package():
    manifest = (PREP / "TARGET_PACKAGE.sha256").read_bytes()
    actual = sha(manifest)
    verify(actual == MANIFEST, actual, MANIFEST)
    members = {}
    for line in manifest.decode("ascii").splitlines():
        wanted, string = line.split("  ")
        name = PurePosixPath(string)
        verify(not name.is_absolute() and ".." not in name.parts and name.as_posix() not in members
               and name.as_posix() == string, string, "unique relative package member")
        actual = sha((PREP / string).read_bytes())
        verify(actual == wanted, f"{actual} {string}", wanted)
        members[string] = wanted
    verify(len(members) == 72, len(members), 72)


def receipt(invocation):
    text = invocation.read_text(encoding="utf-8")
    results = re.findall(r"^\[ssh_log\] #(\d+) host=10\.4\.42\.241 rc=([^\r\n]+)$", text, re.M)
    verify(len(results) == 1, results, "one 241 invocation")
    number, result = results[0]
    path = LOG / f"{int(number):04d}_10.4.42.241"
    meta = json.loads((path / "meta.json").read_bytes())
    verify(str(meta["rc"]) == result and meta["host"] == "10.4.42.241",
           (meta["host"], str(meta["rc"])), ("10.4.42.241", result))
    sent = (SITE / "preflight_241.sh").read_bytes()
    normalized = (path / "request.txt").read_text(encoding="utf-8").encode("utf-8")
    verify(sent == normalized and sha(sent) == meta["request_sha256"], sha(sent), meta["request_sha256"])
    streams = {}
    for channel in ("stdout", "stderr"):
        raw = (path / (channel + ".txt")).read_bytes()
        actual = sha(raw)
        verify(actual == meta[channel + "_sha256"], actual, meta[channel + "_sha256"])
        streams[channel] = raw.decode("utf-8", errors="replace")
    stdout = streams["stdout"]
    rows = [json.loads(line[len("ENVIRONMENT "):]) for line in stdout.splitlines() if line.startswith("ENVIRONMENT ")]
    marker = re.search(r"^CL770_STAGE1_READONLY_PREFLIGHT_PASS ENV_ROOT=(\S+) PYTHON=(\S+)$", stdout, re.M)
    ok = meta["rc"] == 0 and marker is not None and [r["phase"] for r in rows] == ["outside", "inside"] \
        and all(r["passes"] for r in rows)
    report = {"observed": "pass" if ok else "stop", "expected": "read-only site preflight pass", "receipt": str(path),
              "meta": meta, "observations": rows, "success_marker": marker.groups() if marker else None}
    print("PREFLIGHT " + json.dumps(report, sort_keys=True), flush=True)
    return 0 if ok else 1


if __name__ == "__main__":
    if sys.argv[1:] == ["package"]:
        package()
    elif len(sys.argv) == 3 and sys.argv[1] == "receipt":
        sys.exit(receipt(Path(sys.argv[2])))
    else:
        sys.exit(64)
