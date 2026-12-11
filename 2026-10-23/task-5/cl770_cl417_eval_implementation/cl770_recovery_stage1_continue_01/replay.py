"""Repeat the real Windows receipt and continuation interface before any live calls."""
import copy
from dataclasses import replace
import json
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parent))
import continue_stage1 as live

REPLAY = live.RECORDS / "replay_inputs"


def good(condition, name, observed, expected):
    live.require(condition, name)
    print(f"{name} observed={observed!r} expected={expected!r}", flush=True)


def wrapper_bytes(number, receipt):
    meta = json.loads(receipt.meta)
    footer = f"\n[ssh_log] #{number} host={meta['host']} rc={meta['rc']}\n".encode()
    return receipt.stdout + footer


def mock_receipt(number, rc, stdout, request=b"offline only\n"):
    meta = {"n": number, "host": live.HOST, "rc": rc, "request_sha256": live.sha(request),
            "stdout_sha256": live.sha(stdout), "stderr_sha256": live.sha(b""),
            "start": "2026-12-02T00:00:00+08:00", "end": "2026-12-02T00:00:01+08:00"}
    return live.RawReceipt(json.dumps(meta).encode(), request, stdout, b"")


def main():
    old = live.prior_stage()
    state, baseline = live.historical(old)
    results = {}
    for role, n in (("land", 5210), ("failure", 5211)):
        original = live.read_raw(n)
        request_sha = json.loads(original.meta)["request_sha256"]
        out = (live.OLD / "records" / f"{role}_wrapper.stdout.txt").read_bytes()
        err = (live.OLD / "records" / f"{role}_wrapper.stderr.txt").read_bytes()
        good(b"\r\n" in out, role + " original framing", "CRLF", "CRLF")
        a = live.bind(role, 0, out, err, request_sha, lambda _: original)
        b = live.bind(role, 0, out.replace(b"\r\n", b"\n"), err.replace(b"\r\n", b"\n"), request_sha, lambda _: original)
        good(a == b and a[0]["meta"]["rc"] == 0, role + " CRLF and LF", [a[0]["meta"]["rc"], b[0]["meta"]["rc"]], [0, 0])
        results[role + "_CRLF_LF"] = "pass"
        live.save(REPLAY / role / "CRLF.stdout.txt", out)
        live.save(REPLAY / role / "LF.stdout.txt", out.replace(b"\r\n", b"\n"))
    original = live.read_raw(5211)
    out = (live.OLD / "records/failure_wrapper.stdout.txt").read_bytes()
    err = (live.OLD / "records/failure_wrapper.stderr.txt").read_bytes()
    pin = json.loads(original.meta)["request_sha256"]
    footer = out.splitlines(keepends=True)[-1]
    corruptions = {
        "missing": (out[:-len(footer)], original, pin),
        "duplicate": (out + footer, original, pin),
        "wrong_host": (out[:-len(footer)] + footer.replace(b"10.4.42.241", b"10.4.42.240"), original, pin),
        "wrong_number": (out, replace(original, meta=json.dumps(dict(json.loads(original.meta), n=5212)).encode()), pin),
        "wrong_request": (out, original, "0" * 64),
        "wrong_status": (out[:-len(footer)] + footer.replace(b"rc=0", b"rc=1"), original, pin),
        "truncated": (out[10:], original, pin),
        "truncated_footer": (out[:-2], original, pin),
        "raw_stdout_corrupt": (out, replace(original, stdout=original.stdout + b"x"), pin),
        "raw_stderr_corrupt": (out, replace(original, stderr=b"x"), pin),
        "raw_missing": (out, None, pin),
    }
    for name, (changed_out, changed_raw, changed_pin) in corruptions.items():
        target = REPLAY / "negatives" / name
        live.save(target / "wrapper.stdout.txt", changed_out)
        live.record(target / "expected.json", {"expected": "reject", "request_sha256": changed_pin})
        if changed_raw:
            for kind, data in vars(changed_raw).items():
                live.save(target / (kind + ".raw"), data)
        def lookup(_):
            if changed_raw is None:
                raise FileNotFoundError("offline missing raw log")
            return changed_raw
        reason = None
        try:
            live.bind("precheck", 0, changed_out, err, changed_pin, lookup)
        except ValueError as exc:
            reason = str(exc)
        good(reason is not None, name, reason, "reject")
        results[name] = reason

    for status in (24, "timeout"):
        data = mock_receipt(6001, status, b"")
        info, _ = live.bind("healthy", 0, wrapper_bytes(6001, data), b"", live.sha(data.request), lambda _: data)
        good(info["meta"]["rc"] == status, "remote status preserved", info["meta"]["rc"], status)
    results["remote_status_preserved"] = [24, "timeout"]

    # Only the readback finalizer is a stub here. The real controller and both
    # generation receipt acceptors run, with original precheck bytes and mock transport.
    precheck = original.stdout
    valid_site = b'CONTINUATION_SITE {"host":"newslab-server-241","uid":1000090,"account":"thsxw","free_bytes":999999999}\n'
    def generated(role):
        root = old.SITE_BASE + role
        python = state["environment"]["interpreter"]["path"]
        argv = ["bash", root + "/package/run_generated_target.sh", root, python.rsplit("/bin/", 1)[0],
                python, "generate", "generated-only"]
        proof = {"passes": True}
        return ("IDENTITY " + json.dumps({"observed": state["environment"], "expected": state["environment"]}) + "\n"
                "GENERATION_START " + json.dumps({"role": role, "argv": argv}) + "\n"
                "GENERATING_PROCESS " + json.dumps({"role": role, **proof}) + "\n"
                "GENERATION_CLOSED " + json.dumps({"passed": True, "launcher_rc": 0, "native_observation": proof}) + "\n"
                + "0" * 64 + " " + root + "/" + old.GEN + "\n").encode()
    happy = ["precheck", "site", "healthy", "fault", "readback"]
    sequences = {"normal": happy, "precheck_fail": ["precheck"], "site_fail": ["precheck", "site"],
                 "healthy_fail": ["precheck", "site", "healthy", "failure"],
                 "parser_fail": ["precheck", "site", "healthy", "failure"],
                 "fault_timeout": ["precheck", "site", "healthy", "fault", "failure"]}
    for scenario, expected in sequences.items():
        invoked = []
        def send(role):
            invoked.append(role)
            number = 6000 + len(invoked)
            streams = {"precheck": precheck, "site": valid_site, "healthy": generated("healthy"),
                       "fault": generated("fault"), "readback": b"", "failure": precheck}
            rc = 24 if (scenario, role) in {("precheck_fail", "precheck"), ("site_fail", "site"),
                                           ("healthy_fail", "healthy")} else 0
            if (scenario, role) == ("fault_timeout", "fault"):
                rc = "timeout"
            data = mock_receipt(number, rc, streams[role])
            framed = wrapper_bytes(number, data)
            if (scenario, role) == ("parser_fail", "healthy"):
                framed = framed[:-1]
            return live.bind(role, 0, framed, b"", live.sha(data.request), lambda _: data)
        outcome = live.continue_landed(old, send, copy.deepcopy(state), baseline, lambda *_: {"offline": True})
        status = "pass" if scenario == "normal" else "stop"
        good(outcome["status"] == status and invoked == expected and "land" not in invoked,
             scenario, (outcome["status"], invoked), (status, expected))
        results[scenario] = outcome
    live.record(live.RECORDS / "replay_summary.json", {"status": "pass", "results": results})


if __name__ == "__main__":
    main()
