"""Exercise the changed runtime branches with unmodified NVIDIA output shapes."""
import ast
import copy
import json
import re
from types import SimpleNamespace

import build_nss_r4_requests_v1 as baseline
import build_shadow_ordinal_r5 as candidate
import verify_nss_r4_requests_v1 as wire_gate


def definitions(raw, names, values):
    parsed = ast.parse(raw)
    nodes = [item for item in parsed.body if isinstance(item, (ast.FunctionDef, ast.ClassDef)) and item.name in names]
    assert {item.name for item in nodes} == set(names)
    exec(compile(ast.Module(body=nodes, type_ignores=[]), "<bound-role>", "exec"), values)
    return values


def check_watcher(watcher):
    gpu, bus = candidate.GPU, candidate.BUS

    def bracket(query, select):
        return query(), select(query())

    authority = dict(
        CARDS={bus: 0}, CARD_UUID=gpu, BUS=bus, MIN_FREE=16384, UID=1000090, MPS_NAME="nvidia-cuda-mps-server",
        BRIDGE=SimpleNamespace(bracket=bracket, owner=lambda _pair, pid, watcher: 1000090 if pid == 2000 else 1000091),
        SHADOW={"table_pids": lambda _raw, indices: dict.fromkeys([2000, 2001]) if list(indices) == [0] else {}}, re=re,
    )
    watcher = definitions(watcher, {"cards"}, authority)

    def observe(board, process=""):
        watcher["smi"] = lambda query: board if query else "Processes:\n" + process
        return watcher["cards"]()

    good = f"0, {bus}, {gpu}, 1024, 32768\n"
    assert observe(good)[bus]["qualifies"]
    assert not observe(good, "| 0 N/A N/A 2000 C python |")[bus]["qualifies"]
    assert not observe(good, "| 0 N/A N/A 2001 M nvidia-cuda-mps-server |")[bus]["qualifies"]
    assert not observe(good.replace("1024", "22000"))[bus]["qualifies"]
    assert observe(good + good) == observe(good.replace(gpu, "GPU-wrong")) == observe("1" + good[1:]) == {}


def check_broker(broker):
    target = candidate.GPU
    responses = [f"0, {candidate.BUS}, {target}\n", f"8201, {target}\n391, GPU-unrelated\n",
                 "Processes:\n| 0 N/A N/A 8202 G /usr/bin/Xorg |\n| 1 N/A N/A 391 C python |"]

    def execute(args, **kw):
        assert args[0] == "/usr/bin/nvidia-smi" and kw["check"] is True
        return SimpleNamespace(stdout=responses.pop(0))

    fn = definitions(broker, {"target_gpu_pids"},
                     {"subprocess": SimpleNamespace(run=execute, DEVNULL=-3), "GPU": target, "re": re})["target_gpu_pids"]
    assert fn() == {8201, 8202} and not responses
    responses.append(f"1, {candidate.BUS}, {target}\n")
    try:
        fn()
    except ValueError:
        pass
    else:
        raise AssertionError("broker accepted a host-ordinal line in its private mount")


def check_role_bundle():
    old, plan, *_ = baseline.read_original()
    for identity in (candidate.FOREGROUND, candidate.LIVE):
        reference, _, old_deploy = baseline.static_variant(old, plan, identity)
        frozen, deploy = dict(reference), copy.deepcopy(old_deploy)
        candidate.rebind_routes(frozen, deploy, identity)
        for path, raw in frozen.items():
            if path.endswith(".py"):
                compile(raw, path, "exec")
        watcher = "control/watcher/watch_shared.py"
        broker = "control/identity_broker.py"
        checker = "control/check_shared_r2.py"
        observer = "control/observe_shared_r2.py"
        wrapper = "control/watcher/scripts/00000000_04_00.0/" + identity + "/start_241.sh"
        start_table = "control/watcher/SCRIPT_SHA256.json"
        pins = "control/code_pins.json"
        wrapper_job = candidate.SIGNOFF + "job_formal_local.py"
        payload = candidate.SIGNOFF + "job/job_payload.json"
        job = candidate.SIGNOFF + "job/job.json"
        assert {key for key in frozen if frozen[key] != reference[key]} == {
            watcher, broker, checker, observer, wrapper, start_table, pins, wrapper_job, payload, job,
        }
        assert baseline.index(frozen[baseline.SOURCE_INDEX]) == baseline.index(reference[baseline.SOURCE_INDEX])
        assert frozen[baseline.H5_NAME] == old[baseline.H5_NAME]
        assert all(sha == baseline.sha(frozen[candidate.SIGNOFF + role]) for role, sha in deploy["files"].items())
        assert json.loads(frozen[job])["job_payload_sha256"] == baseline.sha(frozen[payload])
        reduced = json.loads(frozen[payload])
        assert reduced["gpu_target"].pop("uuid") == candidate.GPU
        assert (reduced["gpu_target"]["index"], reduced["gpu_target"]["visible"]) == (0, "0")
        assert reduced["runs"][0]["env"]["CUDA_VISIBLE_DEVICES"] == "0"
        reduced["gpu_target"].update(index=1, visible="1")
        reduced["runs"][0]["env"]["CUDA_VISIBLE_DEVICES"] = "1"
        assert reduced == json.loads(reference[payload])
        check_watcher(frozen[watcher])
        check_broker(frozen[broker])
    print("role flow: exact route delta, source/H5 and scientific files retained, watcher/broker positive and fail-closed fixtures PASS")


def main():
    check_role_bundle()
    wire_gate.MANIFEST = candidate.HERE / candidate.MANIFEST
    wire_gate.FOREGROUND, wire_gate.LIVE = candidate.FOREGROUND, candidate.LIVE
    raw = (candidate.HERE / "verify_nss_r4_requests_v1.py").read_text(encoding="utf-8")
    module = vars(wire_gate).copy()
    patched_suffix = candidate.swap(raw[raw.index("def main():"):], 'filename.endswith("PREP_R4_v1.sh")',
                                    'filename.endswith("PREP_R5.sh")')
    exec(compile(patched_suffix, "<wire-gate-r5>", "exec"), module)
    module["main"]()


if __name__ == "__main__":
    main()
