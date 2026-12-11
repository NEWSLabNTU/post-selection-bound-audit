import hashlib
import json
from pathlib import Path
import re
import sys

here = Path(__file__).resolve().parent
logs = here.parent / "cl131_post_seed2_tools/phase_b/ssh_log"
expected = (here.parent / "cl647_cl417_my_release/EXPECTED_RELEASE_LINE_MY.txt").read_bytes()
sha = lambda data: hashlib.sha256(data).hexdigest()
assert sha(expected) == "998b622d0ae8442a01824705865928c835305c9c1ad3224a5a6777b334276279"
mode, = sys.argv[1:]
pins = {"preflight": "b2fb434abe124d0cd8f3b794aaeb8bb418d67ad9b0d21990a245b70002b66a35",
        "release": "e1977be98b0af33d4a2c72eb66eb1dd3997ea6d3ab894c892f9b37c92988b63c"}
rows = [json.loads(row) for row in (logs / "index.jsonl").read_bytes().splitlines()]
meta, = [row for row in rows if row["host"] == "10.4.42.241" and row["request_sha256"] == pins[mode]]
folder = logs / f"{meta['n']:04d}_10.4.42.241"
print(json.dumps(meta, sort_keys=True), flush=True)
assert meta == json.loads((folder / "meta.json").read_bytes()) and meta["rc"] == 0
raw = (folder / "stdout.txt").read_bytes()
assert sha(raw) == meta["stdout_sha256"]
lines = raw.decode().splitlines()
if mode == "preflight":
    markers = [i for i, line in enumerate(lines) if line.startswith(("CHECK ", "MY_PREFLIGHT "))]
    ids = ["cl417-my-smokeb2-s20261007-v3", "cl417-my-smokeb3-s20261007-v3", "cl417-my-s20261007-v3"]
    assert [lines[i] for i in markers[:-1]] == ["CHECK " + rid for rid in ids]
    manifest = "27d145bb73e1d8cb1f1535c0e0ca630185752654f62a7c0ad1fd71293bb7c4f9"
    for start, end in zip(markers, markers[1:]):
        block = lines[start + 1:end]
        assert not any(line.startswith("STOP") for line in block)
        assert [line for line in block if line.startswith("manifest=")] == ["manifest=" + manifest]
    value = json.loads(lines[markers[-1]].removeprefix("MY_PREFLIGHT "))
    assert value["targets_present"] == dict.fromkeys(
        ["my_r3/code", "my_r3/runtime", "smoke/my_r3_b2", "smoke/my_r3_b3"], False)
    assert value["release_present"] is False and value["my_phase"] == "waiting_release"
    assert sha((value["release_expected"] + "\n").encode()) == sha(expected)
    assert value["gpu1_compute_processes"]["own"] == 0
    initial = value["mx_initial_sha256"]
    assert set(initial) == {"initial_model_state.pt", "initial_state_record.json", "initial_state_first_forward.json"}
    assert all(re.fullmatch("[0-9a-f]{64}", digest) for digest in initial.values())
    prior = (logs / "2937_10.4.42.241/stdout.txt").read_bytes()
    assert sha(prior) == "54d4887ddb04669faf7f633afb58bd2ecb40f09776a44ed2283fe2cd290a9aca"
    prior = next(json.loads(line) for line in prior.splitlines() if line.startswith(b"{"))
    params, = [event["state_file_sha256"] for event in prior["device_and_forward_events"]
               if event["kind"] == "initial_state_recorded"]
    assert initial["initial_model_state.pt"] == params
    assert initial["initial_state_first_forward.json"] == prior["first_forward"]["sha256"]
else:
    value, = [json.loads(line) for line in lines if line.startswith("{")]
    assert value["event"] == "CL417_FORMAL_MY_RELEASE_WRITTEN" and value["bytes_sha256"] == sha(expected)
print(json.dumps(value, sort_keys=True))
print("RESULT: PASS")
