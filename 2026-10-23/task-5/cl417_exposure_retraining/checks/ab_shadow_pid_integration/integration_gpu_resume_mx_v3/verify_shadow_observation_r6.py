"""Check both observer views, the exact observer pin, and the R6 wire."""
import copy
import json

import build_nss_r4_requests_v1 as earlier
import build_shadow_observation_r6 as candidate
from build_shadow_ordinal_r5 import HERE
from verify_shadow_ordinal_r5 import check_broker, check_watcher, definitions
import verify_nss_r4_requests_v1 as wire_gate


def check_mount_selection(checker):
    select = definitions(checker, {"select_observed_board"}, {})["select_observed_board"]
    uuid, bus = candidate.r5.GPU, candidate.r5.BUS
    views = {"host": "mnt:[41]", "projected": "mnt:[42]"}
    host_board, private_board = ["1", bus, uuid, "1024", "32768"], ["0", bus, uuid, "1024", "32768"]
    other = ["0", "00000000:02:00.0", "GPU-other", "1024", "32768"]
    fields = {"approved_observation_mount_namespaces": views, "approved_gpu_index": 1, "shadow_gpu_ordinal": 0}
    seen = []

    def assert_seen(label, got, wanted):
        seen.append((label, got, wanted))

    host = dict(fields, capture_gpu_view="host", capture_mount_namespace=views["host"])
    projected = dict(fields, capture_gpu_view="projected", capture_mount_namespace=views["projected"])
    assert select(host, [other, host_board], assert_seen) == [host_board]
    assert select(projected, [private_board], assert_seen) == [private_board]
    assert seen[-1][1:] == (1, 1)
    assert select(projected, [private_board, host_board], assert_seen) == [private_board]
    assert seen[-1][1:] == (2, 1)
    try:
        select(dict(projected, capture_mount_namespace=views["host"]), [private_board], assert_seen)
    except ValueError:
        pass
    else:
        raise AssertionError("accepted a mislabeled host observation")


def check_roles():
    original, plan, *_ = earlier.read_original()
    manifest = json.loads((HERE / candidate.MANIFEST).read_bytes())
    for mode, identity in (("foreground", candidate.FOREGROUND), ("live", candidate.LIVE)):
        prior, _, initial_plan = earlier.static_variant(original, plan, identity)
        files, deploy = dict(prior), copy.deepcopy(initial_plan)
        candidate.routes(files, deploy, identity)
        r5, equivalent = dict(prior), copy.deepcopy(initial_plan)
        candidate.rebind_r5(r5, equivalent, identity)
        assert deploy == equivalent
        observer = "control/observe_shared_r2.py"
        checker = "control/check_shared_r2.py"
        reader = "control/host_evidence.py"
        assert {k for k, v in files.items() if v != r5[k]} == {observer, checker, reader}
        inventory = {role: {"bytes": len(raw), "sha256": earlier.sha(raw)} for role, raw in files.items()}
        assert inventory == manifest["variants"][mode]["role_inventory"]
        assert f"OBSERVER_SHA = '{earlier.sha(files[observer])}'".encode() in files[reader]
        for role in files:
            if role.endswith(".py"):
                compile(files[role], role, "exec")
        check_watcher(files["control/watcher/watch_shared.py"])
        check_broker(files["control/identity_broker.py"])
        check_mount_selection(files[checker])
    print("R6 role and observer checks PASS: exact observer pin, signed mount selection, unchanged R5 scientific/application payload")


def main():
    check_roles()
    wire_gate.MANIFEST = HERE / candidate.MANIFEST
    wire_gate.FOREGROUND, wire_gate.LIVE = candidate.FOREGROUND, candidate.LIVE
    raw = (HERE / "verify_nss_r4_requests_v1.py").read_text(encoding="utf-8")
    module = vars(wire_gate).copy()
    revised = candidate.swap(raw[raw.index("def main():"):], 'filename.endswith("PREP_R4_v1.sh")',
                             'filename.endswith("PREP_R6.sh")')
    exec(compile(revised, "<wire-gate-r6>", "exec"), module)
    module["main"]()


if __name__ == "__main__":
    main()
