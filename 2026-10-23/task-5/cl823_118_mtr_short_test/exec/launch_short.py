import base64
import json

from remote_io_r2 import HERE, RECORDS, sha, transport


def main():
    frozen = RECORDS / "frozen_run.json"
    checked = json.loads(frozen.read_bytes())
    for file, expected in checked["hashes"].items():
        observed = sha(HERE / file)
        print(f"FROZEN_MATCH {file} observed={observed} expected={expected} match={observed == expected}", flush=True)
        if observed != expected:
            raise ValueError(f"Frozen input differs: {file}")
    fixture = RECORDS / "acceptance_fixtures.txt"
    if (fixture.read_text(encoding="utf-8").splitlines()[-1] != "RESULT: PASS (fixtures)"
            or sha(fixture) != checked["fixture_sha256"]):
        raise ValueError("Acceptance fixtures did not pass")
    build = (RECORDS / "build_118_ssh.txt").read_text(encoding="utf-8").splitlines()
    if build[-1] != "SSH_EXIT=0":
        raise ValueError("Build SSH status differs")
    built = next(json.loads(line) for line in build if line.startswith("{") and '"event": "build_complete"' in line)
    facts = json.loads((RECORDS / "bound_inputs.json").read_bytes())
    preflight = json.loads((RECORDS / "preflight_118.json").read_bytes())
    files = {}
    for path in (HERE / "supp04_train_118.py", HERE / "supervise_118.py", HERE / "ACCEPTANCE_PLAN.md", frozen):
        files[path.name] = {"sha256": sha(path), "data": base64.b64encode(path.read_bytes()).decode("ascii")}
    request = {"dataset": facts["dataset"], "mount_id": preflight["mount"]["id"], "cards": preflight["cards"],
               "build_sha256": built["build_receipt_sha256"], "plan_sha256": files["ACCEPTANCE_PLAN.md"]["sha256"],
               "frozen_sha256": files["frozen_run.json"]["sha256"], "entry_sha256": files["supp04_train_118.py"]["sha256"]}
    payload = json.dumps({"request": request, "files": files}, separators=(",", ":")).encode("utf-8")
    script = HERE / "bootstrap_train_118.py"
    raw = base64.b64encode(script.read_bytes()).decode("ascii")
    code = f"import base64; exec(compile(base64.b64decode({raw!r}), {script.name!r}, 'exec'))"
    transport().logged("118", ["python3", "-I", "-S", "-B", "-c", code], "short_test_118_ssh.txt",
                       payload, (script.name, sha(script)), stream=True)


if __name__ == "__main__":
    main()
