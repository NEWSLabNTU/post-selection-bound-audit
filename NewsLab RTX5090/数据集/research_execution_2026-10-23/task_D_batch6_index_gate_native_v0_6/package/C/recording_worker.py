"""One recording per fresh process. JSON stdin; result marker on stdout.

No commit here. Runtime HELD uses its real PREEXIT allocation; native atexit
cleanup runs normally. Only parent can reconcile residue and commit publication.
"""
from __future__ import annotations
import argparse
import json
import os
import sys
import time
import traceback
from pathlib import Path
import production_entry as converter
from ledger_client import LedgerClient
from runtime_contract import RuntimeGuard, proc_identity, install_no_detach_boundary
from readonly_maps import ReadonlyMapsAdapter, validate as validate_maps

MARKER = "TASK_C_WORKER_RESULT="


def load_sdk():
    # Same imports as the accepted adapter, including the converter's deferred
    # import. Ready means these imports/configuration completed, not DB loaded.
    from nuplan.planning.scenario_builder.nuplan_db.nuplan_scenario import NuPlanScenario
    from nuplan.planning.scenario_builder.nuplan_db.nuplan_scenario_utils import ScenarioExtractionInfo
    from nuplan.common.actor_state.vehicle_parameters import get_pacifica_parameters
    from metadrive.scenario import ScenarioDescription
    import anchor_backward_velocity_adapter
    from scenarionet.converter.nuplan.utils import convert_nuplan_scenario


def install_readonly_maps(binding, map_root):
    return ReadonlyMapsAdapter(binding, map_root)


def run(request):
    client = LedgerClient(request["endpoint"])
    config_path = Path(request["config"])
    if converter.sha256_file(config_path) != request["config_sha256"]:
        raise RuntimeError("worker config hash mismatch")
    raw = json.loads(config_path.read_text(encoding="utf-8"))
    if raw["endpoint"] != request["endpoint"]:
        raise RuntimeError("worker endpoint mismatch")
    for name, sha in request["code_sha256"].items():
        if converter.sha256_file(Path(__file__).parent / name) != sha:
            raise RuntimeError("worker code hash mismatch: " + name)
    mine = proc_identity(os.getpid())
    if mine != request["worker_identity"]:
        raise RuntimeError("spawned PID/start ticks/session identity mismatch")
    publish, runtime = request["publish"], request["runtime"]
    status = client.status()
    for given in (publish, runtime):
        match = [r for r in status["reservations"] if r["token"] == given["token"]]
        if len(match) != 1 or any(match[0][k] != given[k] for k in
                ("token", "task_id", "output_root", "reserved_bytes")) or match[0]["state"] != "ACTIVE":
            raise RuntimeError("worker reservation binding/state mismatch")
    guard = RuntimeGuard(client, runtime, runtime["output_root"], publish["output_root"])
    started = time.time_ns()
    guard.authorize_remaining()  # entire explicit cap granted before first temp creation/import.
    sys.addaudithook(guard.audit)
    try:
        process_boundary = install_no_detach_boundary(request.get("sync_font_discovery"),guard)
        converter.configure_process(guard.task_root)
        import tempfile
        tempfile.tempdir = None  # fresh process, before SDK import; no historical mutation.
        validate_maps(request["readonly_maps"], request["map_root"], explicit=True)
        load_sdk()
        maps_adapter = install_readonly_maps(request["readonly_maps"], request["map_root"])
        guard.authorize_remaining()
        ready = time.time_ns()
        args = argparse.Namespace(list=[Path(request["list"]["path"])], list_sha256=[request["list"]["sha256"]],
            config=config_path, output=Path(publish["output_root"]), runtime_root=guard.task_root,
            dbroot=Path(request["dbroot"]), map_root=Path(request["map_root"]),
            reservation_token=publish["token"], dispatch_context=request["dispatch_context"],
            runtime_guard=guard, prepare_only=True)
        result = converter.convert_scenarios(args, raw, client=client)
        maps_receipt = maps_adapter.finish()
        converted = time.time_ns()
        hold = guard.hold_actual()  # may fail on a prior decrease; NEVER substitute high-water.
        return {"status": "PREPARED_RUNTIME_HELD", "worker": mine, "prepared": result, "runtime_hold": hold,
            "process_boundary": process_boundary,
            "readonly_maps": maps_receipt,
            "timing": {"worker_started_unix_ns": started, "converter_ready_unix_ns": ready,
                "ready_definition": "runtime configured; nuplan/metadrive/scenarionet converter imports returned; before DB conversion",
                "convert_complete_unix_ns": converted, "imports_seconds": (ready-started)/1e9,
                "convert_seconds": (converted-ready)/1e9}}
    except BaseException as exc:
        failure = {"status": "FAILED_PRESERVE_NO_RETRY", "error": f"{type(exc).__name__}: {exc}",
            "worker": mine, "publish_hold": getattr(exc, "ledger_hold", None),
            "publish_hold_error": getattr(exc, "ledger_hold_error", None),
            "process_boundary": locals().get("process_boundary"),
            "readonly_maps": getattr(locals().get("maps_adapter"), "receipt", None)}
        if not guard.held:
            try:
                failure["runtime_hold"] = guard.hold_actual()
            except BaseException as hold_error:
                failure["runtime_hold_error"] = str(hold_error)
        exc.worker_failure = failure
        raise


def main():
    try:
        result = run(json.load(sys.stdin))
        print(MARKER + json.dumps(result, ensure_ascii=False, sort_keys=True), flush=True)
        return 0
    except BaseException as exc:
        print(MARKER + json.dumps(getattr(exc, "worker_failure", {"status": "FAILED_PRESERVE_NO_RETRY",
            "error": str(exc)}), ensure_ascii=False, sort_keys=True), flush=True)
        traceback.print_exc()
        return 1


if __name__ == "__main__":
    raise SystemExit(main())
