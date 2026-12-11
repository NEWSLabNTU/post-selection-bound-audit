"""Read only the exact #2888 transcript and verify its phase dispositions."""
import json
from pathlib import Path

from build_resume_requests_v2 import STATIC_NAME, sha

HERE = Path(__file__).resolve().parent
LOG = HERE.parents[3] / "cl131_post_seed2_tools/phase_b/ssh_log/2888_10.4.42.241"


def main():
    meta = json.loads((LOG / "meta.json").read_bytes())
    stdout = (LOG / "stdout.txt").read_bytes()
    stderr = (LOG / "stderr.txt").read_bytes()
    req = (HERE / STATIC_NAME).read_bytes()
    archive = (LOG / "request.txt").read_bytes()
    frozen = json.loads((HERE / "FROZEN_CL417_RESUME_CPU_REQUESTS_v2.json").read_bytes())
    assert (meta["n"], meta["rc"], meta["host"]) == (2888, 0, "10.4.42.241")
    assert sha(req) == meta["request_sha256"] == sha(archive.replace(b"\r\n", b"\n"))
    assert sha(stdout) == meta["stdout_sha256"] and sha(stderr) == meta["stderr_sha256"] and not stderr
    events = {}
    indices = {}
    for index, line in enumerate(stdout.splitlines(), 1):
        if line.startswith(b"{"):
            row = json.loads(line)
            events.setdefault(row["event"], []).append(row["value"])
            indices.setdefault(row["event"], []).append(index)
    static = events["CPU_STATIC_STAGE"][0]
    assert static["inventory"] == frozen["variants"]["foreground"]["role_inventory"]
    readback = events["PRIVATE_SCOPE_CHECK_RAW"][0]
    assert not readback["stderr"] and readback["rc"] == 0
    private = json.loads(readback["stdout"])
    assert private["active_proc"]["mountpoint"] == "/proc"
    assert " - proc " in private["active_proc"]["raw"]
    assert private["uid_map"] == ["1000090", "1000090", "1"]
    assert private["alternate_proc_mounts"] == [] and private["pid1_host_hidden"] is True
    assert len(private["protected"]) == 13 and set(private["protected"].values()) == {"ENOENT"}
    assert all(x["effective_ro"] for p, x in private["mounts"].items()
               if p == static["root"] + "/fixtures" or p.endswith("UniTraj_dea7c744_worker_patch"))
    stop = events["FOREGROUND_REQUEST_STOP"][0]
    terminal = json.loads(next(x["text"] for x in events["FOREGROUND_CONTROLLER_READBACK"]
                               if x["file"] == "controller_terminal.json"))
    exits = events["FOREGROUND_INDEPENDENT_EXIT"][0]
    final = events["FOREGROUND_CPU_DISPOSITION"][0]
    assert stop["rc"] == terminal["scope_wrapper_rc"] == final["wrapper_rc"] == 0
    assert terminal["attempt_handoff"] is False and terminal["observer_rc"] is None
    assert set(exits) == {"controller", "host_witness", "namespace_wrapper", "private_pid1"}
    assert all(row["absent_two_reads"] == [True, True] for row in exits.values())
    assert final["state"] == "PASS" and final["error"] is None and final["elapsed_s"] < 55
    print(json.dumps({"meta": meta, "lines": indices, "time_of_observation": [meta["start"], meta["end"]],
                      "status": final, "static_roles": len(static["inventory"]),
                      "boot_id": static["boot_id"], "root": static["root"],
                      "deploy_sha256": static["deploy_inputs_sha256"],
                      "predecessor_sha256": static["predecessor_exit_sha256"],
                      "mount": private["active_proc"], "uid_map": private["uid_map"],
                      "namespaces": private["namespaces"], "protected_count": len(private["protected"]),
                      "refused_host_pid_projection": private["pid1_host_hidden"],
                      "exits": exits}, sort_keys=True))


if __name__ == "__main__":
    main()
