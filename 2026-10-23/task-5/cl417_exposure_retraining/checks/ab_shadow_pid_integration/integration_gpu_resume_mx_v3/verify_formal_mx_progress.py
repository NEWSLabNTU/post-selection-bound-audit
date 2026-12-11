"""Reconcile two raw formal-start receipts for the same running training entry."""
import argparse
import json

from build_shadow_ordinal_r5 import BUS, GPU, HERE, encode, require, sha


SOURCE = "CL417_241_READ_ONLY_FORMAL_MX_START.sh"
TRANSPORT = "cl131_post_seed2_tools/phase_b/ssh_log"


def load(number, expected):
    folder = HERE.parents[3] / TRANSPORT / f"{number:04d}_10.4.42.241"
    meta = json.loads((folder / "meta.json").read_bytes())
    raw = (folder / "stdout.txt").read_bytes()
    require(meta["rc"] == 0 and meta["request_sha256"] == expected
            and meta["stdout_sha256"] == sha(raw) and meta["host"] == "10.4.42.241",
            "unbound formal progress receipt")
    host, body = raw.splitlines()
    require(host.decode().startswith(f"1, {BUS}, {GPU}, "), "host GPU association differs")
    row = json.loads(body)
    require(row["event"] == "CL417_FORMAL_MX_PROGRESS" and row["mx_state"]["phase"] == "launched"
            and not row["mx_alert"] and row["my_release_present"] is False and row["terminal"] is None,
            "formal watcher has an unresolved hold or identity")
    require(row["entry"]["ppid"] == row["job"]["pid"] and row["entry_nvml_raw"], "entry GPU proof missing")
    require(all([part.strip() for part in line.split(",")][:2] == [str(row["entry"]["pid"]), GPU]
                for line in row["entry_nvml_raw"]), "production entry associated with another GPU")
    require(row["cuda_env"] == {"CUDA_DEVICE_ORDER": "PCI_BUS_ID", "CUDA_VISIBLE_DEVICES": "1"},
            "bound production token differs")
    events = row["device_and_forward_events"]
    require([e["kind"] for e in events] == ["gpu_bus_checked", "initial_state_recorded", "initial_state_first_forward"],
            "native device and first-forward record order differs")
    device = events[0]
    require((device["device"], device["bus_id"], device["bound_bus_id"]) == (0, BUS, BUS),
            "native logical GPU is misbound")
    forward = row["first_forward"]
    require(forward["at_first_step"] is True and forward["equal_to_batch_start"] is True
            and forward["position"]["epoch"] == 1 and forward["position"]["global_step"] == 0
            and events[-1]["record_sha256"] == forward["sha256"], "native first-forward proof differs")
    step = row["latest_steps"][-1]
    require(step["global_step"] > 0, "formal training has not advanced")
    result = {name: [row[name]["pid"], row[name]["ticks"]] for name in ("watcher", "job", "entry")}
    result.update(log=number, observation_time=meta["end"], stdout_sha256=sha(raw), native_run_id=row["native_run_id"],
                  config_sha256=row["config_sha256"], first_forward_sha256=forward["sha256"],
                  latest_step=step, entry_nvml_raw=row["entry_nvml_raw"], my_phase=row["my_state"]["phase"])
    return result


def main():
    args = argparse.ArgumentParser()
    args.add_argument("first_log", type=int)
    args.add_argument("second_log", type=int)
    options = args.parse_args()
    reader_sha = sha((HERE / SOURCE).read_bytes())
    first = load(options.first_log, reader_sha)
    second = load(options.second_log, reader_sha)
    stable = ("watcher", "job", "entry", "native_run_id", "config_sha256", "first_forward_sha256")
    require(first["log"] < second["log"] and first["observation_time"] < second["observation_time"],
            "receipts are not independent ordered observations")
    require(all(first[key] == second[key] for key in stable), "formal process or native record changed")
    require(first["latest_step"]["global_step"] < second["latest_step"]["global_step"], "step growth not established")
    result = {"status": "LAUNCHED_AND_STEPS_ADVANCING", "host_index": 1, "gpu_bdf": BUS, "gpu_uuid": GPU,
              "readback_request_sha256": reader_sha, "observations": [first, second]}
    data = encode(result)
    out = HERE / "FORMAL_MX_V3_START_VERIFIED.json"
    with out.open("xb") as stream:
        stream.write(data)
    print(json.dumps(dict(result, verification_sha256=sha(data)), sort_keys=True))


if __name__ == "__main__":
    main()
