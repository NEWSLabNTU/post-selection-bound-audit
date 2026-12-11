"""Run the frozen Stage 1 sequence and retain the original logged receipts."""
import base64
import hashlib
import io
import json
import os
from pathlib import Path, PurePosixPath
import re
import subprocess
import sys
import zipfile

ROOT = Path(__file__).resolve().parent
T5 = ROOT.parents[1]
WRAPPER = T5 / "cl131_post_seed2_tools/phase_b/ssh_log.py"
RECORDS = ROOT / "records"
ROLES = ("healthy", "fault")
SITE_BASE = "/tmp/cl770_production_recovery_acceptance_01/cl765gen01-"
GEN = "staging/GENERATION.json"
ENV = "staging/ENVIRONMENT.json"
RECIPE = "staging/comparison_recipe.json"
FILES = (GEN, ENV, RECIPE, "staging/audits/generated_b3_raw.json", "staging/audits/generated_b3_inputs.json",
         "staging/audits/M_X_label_free.json", "staging/audits/M_Y_label_free.json", "stage1_generation_started.json",
         "stage1_launcher_identity.json", "stage1_generation_closed.json", "stage1_landing_started.json",
         "stage1_landing_closed.json")


def sha(raw):
    return hashlib.sha256(raw).hexdigest()


def check(condition, observed, wanted):
    line = f"observed={observed!r} expected={wanted!r}"
    if not condition:
        raise ValueError(line)
    print(line, flush=True)


def put(path, raw):
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("xb") as stream:
        stream.write(raw)


def save(path, data):
    put(path, (json.dumps(data, indent=2, sort_keys=True) + "\n").encode("utf-8"))


def load(path):
    return json.loads(path.read_bytes())


def verify_local(freeze_pin):
    path = RECORDS / "execution_freeze.json"
    check(sha(path.read_bytes()) == freeze_pin, sha(path.read_bytes()), freeze_pin)
    freeze = load(path)
    for name, pin in freeze["files"].items():
        actual = sha((ROOT / name).read_bytes())
        check(actual == pin, f"{name} {actual}", pin)
    actual = sha(WRAPPER.read_bytes())
    check(actual == freeze["wrapper_sha256"], actual, freeze["wrapper_sha256"])
    commands = load(RECORDS / "requests.json")
    for role, entry in commands["requests"].items():
        request = ROOT / entry["filename"]
        check(request.parent == ROOT and entry["filename"] == f"request_{role}.sh", request.name, role)
        check(sha(request.read_bytes()) == entry["sha256"], sha(request.read_bytes()), entry["sha256"])
    return commands


def invoke(role, commands, sent):
    entry = commands["requests"][role]
    request = ROOT / entry["filename"]
    argv = [sys.executable, str(WRAPPER), "10.4.42.241", "--script", str(request), "--timeout", str(entry["timeout"])]
    save(RECORDS / (role + "_local_invocation.json"), {"argv": argv, "request_sha256": entry["sha256"]})
    sent.append(role)
    result = subprocess.run(argv, cwd=T5, capture_output=True, check=False,
                            env={**os.environ, "PYTHONIOENCODING": "utf-8"})
    put(RECORDS / (role + "_wrapper.stdout.txt"), result.stdout)
    put(RECORDS / (role + "_wrapper.stderr.txt"), result.stderr)
    matches = re.findall(rb"^\[ssh_log\] #(\d+) host=10\.4\.42\.241 rc=([^\r\n]+)$", result.stdout, re.M)
    check(result.returncode == 0 and len(matches) == 1, (role, result.returncode, matches), "single wrapper receipt")
    number, remote_rc = matches[0]
    raw = WRAPPER.parent / "ssh_log" / (number.decode().zfill(4) + "_10.4.42.241")
    meta = load(raw / "meta.json")
    exact_request = (raw / "request.txt").read_text(encoding="utf-8").encode("utf-8")
    check(entry["sha256"] == meta["request_sha256"] == sha(exact_request), meta["request_sha256"], entry["sha256"])
    check(str(meta["rc"]).encode() == remote_rc, (role, meta["n"], meta["rc"]), ("wrapper bound", remote_rc))
    for channel in ("stdout", "stderr"):
        actual = sha((raw / (channel + ".txt")).read_bytes())
        check(actual == meta[channel + "_sha256"], actual, meta[channel + "_sha256"])
    info = {"role": role, "raw_directory": str(raw), "meta": meta}
    save(RECORDS / (role + "_receipt.json"), info)
    print(f"RECEIPT role={role} n={meta['n']} rc={meta['rc']} start={meta['start']} end={meta['end']}", flush=True)
    return info, (raw / "stdout.txt").read_text(encoding="utf-8")


def rows(stdout, event, amount):
    out = [json.loads(line[len(event) + 1:]) for line in stdout.splitlines() if line.startswith(event + " ")]
    check(len(out) == amount, (event, len(out)), amount)
    return out


def accept(role, info, stdout, state):
    check(info["meta"]["rc"] == 0, (role, info["meta"]["rc"]), (role, 0))
    if role == "land":
        observed, = rows(stdout, "SITE_BEFORE", 1)
        check(observed["scratch_free"] >= 536870912 and list(observed["roots_absent"]) ==
              sorted(SITE_BASE + r for r in ROLES) and all(observed["roots_absent"].values()),
              observed, "both named roots absent and at least 512 MiB")
        identity, = rows(stdout, "IDENTITY", 1)
        check(identity["observed"] == identity["expected"], identity["observed"]["interpreter"], identity["expected"]["interpreter"])
        state["environment"] = identity["expected"]
        landed = rows(stdout, "LANDED", 2)
        check([r["role"] for r in landed] == list(ROLES), [r["role"] for r in landed], ROLES)
        state["packages"] = {entry["role"]: entry["package"] for entry in landed}
        check(all(len(v["files"]) == 72 for v in state["packages"].values()) and
              state["packages"]["healthy"]["files"] == state["packages"]["fault"]["files"],
              [len(v["files"]) for v in state["packages"].values()], "72 identical files per role")
    else:
        start, = rows(stdout, "GENERATION_START", 1)
        process, = rows(stdout, "GENERATING_PROCESS", 1)
        close, = rows(stdout, "GENERATION_CLOSED", 1)
        default = SITE_BASE + role
        expected = ["bash", default + "/package/run_generated_target.sh", default,
                    state["environment"]["interpreter"]["path"].rsplit("/bin/", 1)[0],
                    state["environment"]["interpreter"]["path"], "generate", "generated-only"]
        check(start["argv"] == expected and start["role"] == role, start["argv"], expected)
        check(close["passed"] and close["launcher_rc"] == 0 and process["passes"]
              and close["native_observation"] == {k: v for k, v in process.items() if k != "role"},
              (role, close["launcher_rc"], process["passes"]), (role, 0, True))
        refs = re.findall(r"^([a-f0-9]{64}) (" + re.escape(default + "/" + GEN) + r")$", stdout, re.M)
        check(len(refs) == 1, refs, "one completed generation manifest")
        state[role] = {"generated": refs[0][0], "close": close, "ssh_number": info["meta"]["n"]}


def preserved_readback(info, stdout, state):
    check(info["meta"]["rc"] == 0, info["meta"]["rc"], 0)
    remote_cases = rows(stdout, "READBACK_CASE", 2)
    wrapped, = rows(stdout, "READBACK_BYTES", 1)
    raw = base64.b64decode(wrapped["base64"], validate=True)
    check(len(raw) == wrapped["size"] and sha(raw) == wrapped["sha256"], sha(raw), wrapped["sha256"])
    put(RECORDS / "remote_readback.zip", raw)
    receipts = {}
    with zipfile.ZipFile(io.BytesIO(raw)) as archive:
        valid_members = {role + "/" + name for role in ROLES for name in FILES}
        names = archive.namelist()
        check(set(names) == valid_members and len(names) == len(valid_members), len(names), len(valid_members))
        for role, site in zip(ROLES, remote_cases):
            case = ROOT / "readback" / role
            default = SITE_BASE + role
            check(site["role"] == role and site["root"] == default and site["verified_inputs"] == 549
                  and site["later_phase_paths_absent"] and site["package"] == state["packages"][role],
                  (site["role"], site["root"], site["verified_inputs"]), (role, default, 549))
            for name in FILES:
                data = archive.read(role + "/" + name)
                actual = sha(data)
                check(actual == site["copies"][name], (role, name, actual), site["copies"][name])
                put(case / name, data)
            generation = load(case / GEN)
            recipe_sha = sha((case / RECIPE).read_bytes())
            count = (generation["windows"], generation["matched_recordings"], len(generation["files"]))
            recs = len({row["recording_id"] for row in generation["rows"]})
            check(count == (40, 40, 549) and len(generation["rows"]) == recs == 40 and generation["generated_only"],
                  (role, count, recs), (role, (40, 40, 549), 40))
            check(sha((case / GEN).read_bytes()) == state[role]["generated"]
                  and generation["paired_recipe"]["sha256"] == recipe_sha, (role, recipe_sha), "generation stdout and recipe pins")
            check(load(case / ENV) == state["environment"], (role, load(case / ENV)["interpreter"]), "current env binding")
            for arm in ("M_X", "M_Y"):
                completed = generation["arms"][arm]["generated_f3_numeric"]
                check(completed == {"method": "original_CL149_run_gate_with_generated_DictTruth", "passed": True, "windows": 40},
                      (role, arm, completed), "original generated F3 pass at 40")
                h5 = site["h5"][arm]
                stored = {row["path"]: row["sha256"] for row in generation["files"]}
                check(h5["path"] == default + "/inputs/truth/" + arm + ".h5" and stored[h5["path"]] == h5["sha256"]
                      and set(h5["stat"]) == {"st_dev", "st_ino", "st_size", "st_mtime_ns", "st_ctime_ns"}
                      and h5["stat"]["st_size"] > 0, (role, arm, h5), "generated H5 path, digest and Linux stat token")
            audit = load(case / "staging/audits/generated_b3_raw.json")
            systems = [(record["system"], record["result"]["status"], record["result"]["windows"]) for record in audit["systems"]]
            wanted = [(seed, "pass", 40) for seed in (20261006, 20261007, 20261008)]
            check(audit["status"] == "pass" and systems == wanted
                  and generation["b3"]["sha256"] == sha((case / "staging/audits/generated_b3_raw.json").read_bytes()),
                  (role, systems), (role, wanted))
            check(load(case / "stage1_generation_closed.json") == state[role]["close"],
                  role + " original closed receipt", role + " stdout binding")
            save(case / "remote_metadata.json", site)
            receipts[role] = {"generation_sha256": state[role]["generated"], "recipe_sha256": recipe_sha,
                             "environment_sha256": site["copies"][ENV], "root": default,
                             "h5": site["h5"], "source_lock_sha256": generation["source_lock_sha256"],
                             "windows": count[0], "matched_recordings": count[1], "verified_inputs": count[2],
                             "f3": {arm: generation["arms"][arm]["generated_f3_numeric"] for arm in ("M_X", "M_Y")},
                             "b3": systems, "ssh_number": state[role]["ssh_number"]}
    check(receipts["healthy"]["recipe_sha256"] == receipts["fault"]["recipe_sha256"],
          [r["recipe_sha256"] for r in receipts.values()], "one native recipe digest")
    save(ROOT / "NEXT_CAMPAIGN_BINDINGS_DRAFT.json", {"status": "draft_for_review", "stage": "generation_only",
                                                      "roles": receipts, "readback_sha256": wrapped["sha256"]})
    return receipts


def main(freeze_pin):
    commands = verify_local(freeze_pin)
    sent, state = [], {}
    save(RECORDS / "stage1_attempt.json", {"freeze_sha256": freeze_pin, "sequence": ["land", *ROLES, "readback"]})
    try:
        for role in ("land", *ROLES):
            info, stdout = invoke(role, commands, sent)
            accept(role, info, stdout, state)
        info, stdout = invoke("readback", commands, sent)
        actual = preserved_readback(info, stdout, state)
    except Exception as exc:
        fallback = {"status": "not_run"}
        if sent:
            try:
                info, stdout = invoke("failure", commands, sent)
                fallback = {"status": "read_only_recorded", "receipt": info}
            except Exception as read_error:
                fallback = {"status": "unknown", "error": str(read_error)}
        save(RECORDS / "stage1_outcome.json", {"status": "stop", "calls": sent, "cause": str(exc), "fallback": fallback})
        print("STAGE1_STOP " + str(exc), flush=True)
        return 1
    save(RECORDS / "stage1_outcome.json", {"status": "pass", "calls": sent, "cases": actual})
    print("STAGE1_PASS " + json.dumps(actual, sort_keys=True), flush=True)
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1]))
