"""Recheck the original land and read-only stop receipts without any network calls."""
import base64
import hashlib
import json
from pathlib import Path
import re

BASE = Path(__file__).resolve().parent
RECORDS = BASE / "records"
WRAPPER_LOG = BASE.parents[1] / "cl131_post_seed2_tools/phase_b/ssh_log"
MANIFEST = BASE.parent / "cl770_recovery_environment_fix_01/TARGET_PACKAGE_ENV_FIX_01.sha256"
ROLES = ("healthy", "fault")
ROOT_PREFIX = "/tmp/cl770_production_recovery_acceptance_01/cl765gen01-"
LEGACY = re.compile(rb"^\[ssh_log\] #(\d+) host=10\.4\.42\.241 rc=([^\r\n]+)$", re.M)
LABEL = re.compile(rb"\[ssh_log\] #(\d+) host=10\.4\.42\.241 rc=([^\r\n]+)")


def sha(data):
    return hashlib.sha256(data).hexdigest()


def verify(ok, observed, wanted):
    print(f"observed={observed!r} expected={wanted!r}", flush=True)
    if not ok:
        raise ValueError("saved reply check failed")


def read_json(path):
    return json.loads(path.read_bytes())


def write_once(path, data):
    path.parent.mkdir(exist_ok=True, parents=True)
    with path.open("xb") as stream:
        stream.write(data)


def calls(role, number, request_map):
    raw = (RECORDS / (role + "_wrapper.stdout.txt")).read_bytes()
    footer = [line for line in raw.splitlines(keepends=True) if line.startswith(b"[ssh_log]")]
    verify(len(footer) == 1 and footer[0].endswith(b"\r\n") and not LEGACY.findall(raw),
           {"role": role, "raw_footer": footer, "original_matches": LEGACY.findall(raw)}, "one saved CRLF footer")
    current = [LABEL.fullmatch(line) for line in raw.splitlines() if line.startswith(b"[ssh_log]")]
    verify(len(current) == 1 and current[0] and current[0].groups() == (str(number).encode(), b"0"),
           [x.groups() if x else None for x in current], (str(number), 0))
    receipt = WRAPPER_LOG / (f"{number:04d}_10.4.42.241")
    meta = read_json(receipt / "meta.json")
    sent = (receipt / "request.txt").read_text(encoding="utf-8").encode()
    verify(meta["n"] == number and meta["rc"] == 0 and meta["host"] == "10.4.42.241",
           (meta["n"], meta["rc"], meta["host"]), (number, 0, "10.4.42.241"))
    verify(sha(sent) == meta["request_sha256"] == request_map[role]["sha256"],
           sha(sent), request_map[role]["sha256"])
    for channel in ("stdout", "stderr"):
        v = sha((receipt / (channel + ".txt")).read_bytes())
        verify(v == meta[channel + "_sha256"], v, meta[channel + "_sha256"])
    return {"path": str(receipt), "meta": meta}, (receipt / "stdout.txt").read_text(encoding="utf-8")


def rows(raw, label, count):
    items = [json.loads(line[len(label) + 1:]) for line in raw.splitlines() if line.startswith(label + " ")]
    verify(len(items) == count, (label, len(items)), count)
    return items


def main():
    request_map = read_json(RECORDS / "requests.json")["requests"]
    summary = read_json(RECORDS / "stage1_outcome.json")
    verify(summary["status"] == "stop" and summary["calls"] == ["land", "failure"], summary["calls"], ["land", "failure"])
    land, landing = calls("land", 5210, request_map)
    recovery, inspection = calls("failure", 5211, request_map)
    site, = rows(landing, "SITE_BEFORE", 1)
    expected_roots = {ROOT_PREFIX + role: True for role in ROLES}
    verify(site["roots_absent"] == expected_roots and site["scratch_free"] >= 536870912,
           site, ("fresh roots", "512 MiB or more"))
    identity, = rows(landing, "IDENTITY", 1)
    verify(identity["observed"] == identity["expected"], identity["observed"], identity["expected"])
    raw_manifest = MANIFEST.read_bytes()
    expected = {item.split("  ")[1]: item.split("  ")[0] for item in raw_manifest.decode("ascii").splitlines()}
    verify(len(expected) == 72, len(expected), 72)
    evidence = {}
    for role, landed, state in zip(ROLES, rows(landing, "LANDED", 2), rows(inspection, "FAILURE_READBACK", 2)):
        expected_package = {"root": ROOT_PREFIX + role + "/package", "manifest_sha256": sha(raw_manifest), "files": expected}
        verify(landed == {"role": role, "package": expected_package},
               (landed["role"], len(landed["package"]["files"])), (role, 72))
        verify(state["role"] == role and state["root"] == ROOT_PREFIX + role and not state["absent"],
               (state["role"], state["root"], state["absent"]), (role, ROOT_PREFIX + role, False))
        wanted_markers = {"stage1_landing_started.json", "stage1_landing_closed.json"}
        markers = state["markers"]
        verify(set(markers) == wanted_markers and not any(state["named_outputs"].values()) and not state["saved_outputs"],
               (sorted(markers), state["named_outputs"]), (sorted(wanted_markers), "no generated outputs"))
        native = {}
        for name, record in markers.items():
            payload = base64.b64decode(record["raw_base64"], validate=True)
            verify(sha(payload) == record["sha256"], sha(payload), record["sha256"])
            native[name] = json.loads(payload)
            write_once(BASE / "readback_landing" / role / name, payload)
        verify(native["stage1_landing_closed.json"]["package"] == expected_package,
               (role, len(native["stage1_landing_closed.json"]["package"]["files"])), (role, 72))
        verify(markers["stage1_landing_started.json"]["recorded_identities_live"] == {"writer": False},
               markers["stage1_landing_started.json"]["recorded_identities_live"], {"writer": False})
        evidence[role] = {"root": state["root"], "package": expected_package, "landing": native,
                          "recorded_writer_exited": True, "readback_utc": state["utc"], "named_outputs": state["named_outputs"]}
    output = {"status": "landing_verified_stage1_stopped", "land": land, "inspection": recovery,
              "site_before": site, "roles": evidence, "generation_sent": [],
              "parser_issue": "captured Windows CRLF footer did not match a bytes regex expecting LF before end of line"}
    write_once(RECORDS / "landing_reconciled.json", (json.dumps(output, indent=2, sort_keys=True) + "\n").encode())
    print("LANDING_VERIFIED roles=2 package_files=72+72 writer_closed=2 generation_sent=0", flush=True)


if __name__ == "__main__":
    main()
