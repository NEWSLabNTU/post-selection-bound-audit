"""Bind the original SSH receipt before continuing the already-landed Stage 1."""
import base64
from dataclasses import dataclass
import hashlib
import importlib.util
import json
import os
from pathlib import Path
import re
import subprocess
import sys

ROOT = Path(__file__).resolve().parent
OLD = ROOT.parent / "cl770_recovery_stage1_generation_01"
T5 = ROOT.parents[1]
RECORDS = ROOT / "records"
WRAPPER = T5 / "cl131_post_seed2_tools/phase_b/ssh_log.py"
LOGS = WRAPPER.parent / "ssh_log"
HOST = "10.4.42.241"
ROLES = ("healthy", "fault")
FOOTER = re.compile(r"\[ssh_log\] #(\d+) host=(\S+) rc=(-?\d+|timeout)")


def require(ok, reason):
    if not ok:
        raise ValueError(reason)


def sha(raw):
    return hashlib.sha256(raw).hexdigest()


def save(path, raw):
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("xb") as stream:
        stream.write(raw)


def record(path, data):
    save(path, (json.dumps(data, indent=2, sort_keys=True) + "\n").encode())


def load(path):
    return json.loads(path.read_bytes())


def normalize(text):
    return text.replace("\r\n", "\n")


@dataclass
class RawReceipt:
    meta: bytes
    request: bytes
    stdout: bytes
    stderr: bytes


def read_raw(number):
    loc = LOGS / f"{number:04d}_{HOST}"
    return RawReceipt(*((loc / name).read_bytes() for name in
                        ("meta.json", "request.txt", "stdout.txt", "stderr.txt")))


def bind(role, wrapper_rc, wrapper_out, wrapper_err, request_sha, lookup):
    require(wrapper_rc == 0, "local transport failed")
    text = normalize(wrapper_out.decode("utf-8"))
    candidates = list(re.finditer(r"(?m)^\[ssh_log\][^\n]*", text))
    require(len(candidates) == 1, "receipt locator missing or ambiguous")
    line = candidates[0]
    footer = FOOTER.fullmatch(line.group())
    require(footer is not None and text[line.end():] == "\n", "malformed or truncated receipt locator")
    number, host, rc = footer.groups()
    number = int(number)
    require(host == HOST and number > 0, "wrong receipt locator host or number")
    try:
        raw = lookup(number)
        meta = json.loads(raw.meta)
    except (OSError, KeyError, ValueError) as exc:
        raise ValueError("located raw receipt missing or invalid") from exc
    require(meta["n"] == number and meta["host"] == HOST, "raw receipt host or number differs")
    status = meta["rc"]
    require((type(status) is int or status == "timeout") and str(status) == rc, "remote exit status differs")
    require(meta["request_sha256"] == request_sha == sha(normalize(raw.request.decode("utf-8")).encode()),
            "request bytes or digest differ")
    for channel in ("stdout", "stderr"):
        require(sha(getattr(raw, channel)) == meta[channel + "_sha256"], "raw " + channel + " digest differs")
    out = raw.stdout.decode("utf-8", "replace")
    err = raw.stderr.decode("utf-8", "replace")
    require(text[:line.start()] == normalize(out + "\n") and
            normalize(wrapper_err.decode("utf-8")) == normalize(err[-4000:]), "wrapper stream differs or is truncated")
    return {"role": role, "raw_directory": str(LOGS / f"{number:04d}_{HOST}"), "meta": meta}, normalize(out)


def prior_stage():
    path = OLD / "execute_stage1.py"
    require(sha(path.read_bytes()) == "57fd12bc08031505eba1787633ed41d1ec8b2599c8602cfd49342b31a892b7ce",
            "inherited acceptance source differs")
    spec = importlib.util.spec_from_file_location("inherited_stage1", path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    module.ROOT = ROOT
    module.RECORDS = RECORDS
    return module


def historical(old):
    snapshot = load(OLD / "records/landing_reconciled.json")
    dispatch = load(OLD / "records/requests.json")["requests"]
    require(snapshot["generation_sent"] == [] and snapshot["status"] == "landing_verified_stage1_stopped",
            "historical state is not landed and unused")
    info, stdout = bind("landing_history", 0, (OLD / "records/land_wrapper.stdout.txt").read_bytes(),
                        (OLD / "records/land_wrapper.stderr.txt").read_bytes(), dispatch["land"]["sha256"], read_raw)
    state = {}
    old.accept("land", info, stdout, state)
    require(info["meta"] == snapshot["land"]["meta"], "historical landing metadata differs")
    require(all(state["packages"][role] == snapshot["roles"][role]["package"] for role in ROLES), "package witness differs")
    return state, snapshot


def check_landed(old, stdout, baseline):
    rows = old.rows(stdout, "FAILURE_READBACK", 2)
    for role, current in zip(ROLES, rows):
        expected = baseline["roles"][role]
        markers = current["markers"]
        require(current["role"] == role and current["root"] == expected["root"] and current["absent"] is False,
                "fixed case absent or changed")
        require(set(markers) == set(expected["landing"]) and current["named_outputs"] == expected["named_outputs"]
                and not any(current["named_outputs"].values()) and not current["saved_outputs"], "unexpected generation state")
        for name, value in markers.items():
            payload = base64.b64decode(value["raw_base64"], validate=True)
            original = (OLD / "readback_landing" / role / name).read_bytes()
            require(payload == original and sha(payload) == value["sha256"]
                    and json.loads(payload) == expected["landing"][name], "landing marker drift")
        require(markers["stage1_landing_started.json"]["recorded_identities_live"] == {"writer": False}, "landing writer live")
        print(f"LANDED_VERIFIED {role} writer=closed outputs=absent", flush=True)


def continue_landed(old, send, state, baseline, finalize):
    calls = []
    seen = {5210, 5211}

    def request(role):
        calls.append(role)
        info, stdout = send(role)
        meta = info["meta"]
        require(meta["n"] not in seen, "receipt number reused")
        seen.add(meta["n"])
        require(meta["rc"] == 0, f"{role} remote rc={meta['rc']}")
        return info, stdout

    try:
        _, stdout = request("precheck")
        check_landed(old, stdout, baseline)
        _, stdout = request("site")
        site, = old.rows(stdout, "CONTINUATION_SITE", 1)
        require((site["host"], site["uid"], site["account"]) == ("newslab-server-241", 1000090, "thsxw")
                and site["free_bytes"] >= 536870912, "site identity or scratch differs")
        print("SITE_ACCEPTED " + json.dumps(site, sort_keys=True), flush=True)
        for role in ROLES:
            info, stdout = request(role)
            identity, = old.rows(stdout, "IDENTITY", 1)
            require(identity["observed"] == identity["expected"] == state["environment"], "generation environment drift")
            old.accept(role, info, stdout, state)
        info, stdout = request("readback")
        result = finalize(info, stdout, state)
    except Exception as exc:
        # Before the first generation, these requests are already read-only.
        fallback = None
        if "healthy" in calls:
            try:
                info, _ = request("failure")
                fallback = info
            except Exception as failure:
                fallback = {"unknown": str(failure)}
        return {"status": "stop", "calls": calls, "cause": str(exc), "failure_readback": fallback}
    return {"status": "pass", "calls": calls, "cases": result}


def main(freeze_sha):
    freeze = RECORDS / "execution_freeze.json"
    require(sha(freeze.read_bytes()) == freeze_sha, "continuation freeze differs")
    plan = load(freeze)
    for name, digest in plan["files"].items():
        require(sha((ROOT / name).read_bytes()) == digest, "frozen input differs: " + name)
    require(load(RECORDS / "replay_summary.json")["status"] == "pass", "offline replay not accepted")
    old = prior_stage()
    state, baseline = historical(old)
    previous = load(OLD / "records/requests.json")["requests"]
    allowed = {"precheck": "failure", "healthy": "healthy", "fault": "fault", "readback": "readback", "failure": "failure"}
    record(RECORDS / "attempt.json", {"freeze_sha256": freeze_sha, "sequence": ["precheck", "site", *ROLES, "readback"]})

    def send(role):
        if role == "site":
            path = ROOT / "check_site.sh"
            bound = {"sha256": plan["files"]["check_site.sh"], "timeout": 60}
        else:
            bound = previous[allowed[role]]
            path = OLD / bound["filename"]
        require(sha(path.read_bytes()) == bound["sha256"], "outbound request changed")
        argv = [sys.executable, str(WRAPPER), HOST, "--script", str(path), "--timeout", str(bound["timeout"])]
        record(RECORDS / f"{role}_invocation.json", {"argv": argv, "sha256": bound["sha256"]})
        run = subprocess.run(argv, cwd=T5, capture_output=True, check=False, env={**os.environ, "PYTHONIOENCODING": "utf-8"})
        save(RECORDS / f"{role}_wrapper.stdout.txt", run.stdout)
        save(RECORDS / f"{role}_wrapper.stderr.txt", run.stderr)
        info, stdout = bind(role, run.returncode, run.stdout, run.stderr, bound["sha256"], read_raw)
        record(RECORDS / f"{role}_receipt.json", info)
        meta = info["meta"]
        print(f"RECEIPT {role} #{meta['n']} rc={meta['rc']} {meta['start']}–{meta['end']}", flush=True)
        return info, stdout

    outcome = continue_landed(old, send, state, baseline, old.preserved_readback)
    record(RECORDS / "outcome.json", outcome)
    print("CONTINUATION " + json.dumps(outcome, sort_keys=True), flush=True)
    return 0 if outcome["status"] == "pass" else 1


if __name__ == "__main__":
    sys.exit(main(sys.argv[1]))
