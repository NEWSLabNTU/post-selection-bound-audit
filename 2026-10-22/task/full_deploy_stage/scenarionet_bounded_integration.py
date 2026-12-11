"""Candidate binding for ScenarioNet's real converter writer entry.

The function intentionally keeps the upstream name and conversion sequence, but
replaces output_path/_tmp/pickle.dump with the recording-scoped bounded adapter.
"""
from __future__ import annotations

from pathlib import Path
from typing import Callable, Iterable, Mapping

from adapter.format_adapters import write_scenarionet_recording
from adapter.bounded_writer import HardLimitStop, StateMismatchStop
from gate_s_runtime import GateSConfig, GateSCoordinator, _canonical_json


def write_to_directory_single_worker(
    convert_func: Callable,
    scenarios: Iterable[object],
    output_path,
    dataset_version,
    dataset_name,
    *,
    bounded_transaction,
    scenario_description,
    scenario_hard_limit_bytes: int,
    summary_hard_limit_bytes: int,
    mapping_hard_limit_bytes: int,
    worker_index: int = 0,
    overwrite: bool = False,
    report_memory_freq=None,
    preprocess=lambda x, worker_index: x,
    **kwargs,
):
    """Run the upstream conversion semantics and publish through one transaction."""
    if output_path not in (None, ""):
        raise ValueError("bounded entry forbids upstream output_path/_tmp writes")
    if overwrite:
        raise ValueError("bounded entry never overwrites")
    if worker_index != 0:
        raise ValueError("Gate S recording publication is single-worker")
    if report_memory_freq is not None:
        raise ValueError("persistent worker logging is disabled; use bounded audit events")
    if "version" in kwargs:
        kwargs.pop("version")
    rows = preprocess(scenarios, worker_index)
    SD = scenario_description

    def converted():
        seen = set()
        for source in rows:
            value = convert_func(source, dataset_version, **kwargs)
            scenario_id = value[SD.ID]
            export_name = SD.get_export_file_name(dataset_name, dataset_version, scenario_id)
            if export_name in seen:
                raise ValueError(f"duplicate ScenarioNet export identity: {export_name}")
            seen.add(export_name)
            if not hasattr(SD, "update_summaries"):
                raise ValueError("ScenarioDescription.update_summaries unavailable")
            SD.update_summaries(value)
            materialized = value.to_dict()
            SD.sanity_check(materialized, check_self_type=True)
            # Use the exact upstream export identity as the summary/mapping key.
            yield export_name, materialized

    write_scenarionet_recording(
        bounded_transaction,
        converted(),
        scenario_hard_limit_bytes=scenario_hard_limit_bytes,
        summary_hard_limit_bytes=summary_hard_limit_bytes,
        mapping_hard_limit_bytes=mapping_hard_limit_bytes,
        preserve_scenario_filenames=True,
    )


def write_to_directory(*args, num_workers=1, bounded_transaction=None, **kwargs):
    """Fail-closed public entry replacing upstream multiprocessing writer."""
    if bounded_transaction is None:
        raise ValueError("bounded_transaction is required; upstream writer path is disabled")
    if num_workers != 1:
        raise ValueError("Gate S bounded publication forbids multiprocessing writers")
    return write_to_directory_single_worker(
        *args, bounded_transaction=bounded_transaction, worker_index=0, **kwargs
    )


def run_scenarionet_converter_recording(
    root: Path,
    config: GateSConfig,
    recording_id: str,
    convert_func: Callable,
    scenarios: Iterable[object],
    dataset_version: str,
    dataset_name: str,
    *,
    scenario_description,
    audit_events: Iterable[Mapping[str, object]],
    preprocess=lambda x, worker_index: x,
    writer_entry=None,
    **convert_kwargs,
) -> Path:
    """Bound the real converter entry, audit log, commit, and stage accounting.

    This is the candidate operational entry.  It creates no child process and
    gives the converter no output path.  All persistent bytes produced by this
    function flow through the recording transaction.
    """
    coordinator = GateSCoordinator(Path(root), config)
    coordinator.assert_stage_closed()
    coordinator.assert_writer_root_allocation_within_peak()
    state = coordinator._read_state()
    if state["reservations"]:
        raise StateMismatchStop("retained failed transaction requires explicit review")
    if len(state["published"]) >= config.max_recordings:
        raise HardLimitStop("Gate S recording count reached")

    tx = coordinator.begin_recording(recording_id, config.recording_hard_limit_bytes)
    log = b"".join(_canonical_json(dict(row)) for row in audit_events)
    tx.write_bytes(
        "control/audit.jsonl",
        log,
        component="control_log",
        hard_limit_bytes=config.audit_log_hard_limit_bytes,
        billing_units={"event_count": log.count(b"\n"), "artifact_count": 1},
    )
    entry = writer_entry or write_to_directory
    entry(
        convert_func,
        scenarios,
        None,
        dataset_version,
        dataset_name,
        num_workers=1,
        bounded_transaction=tx,
        scenario_hard_limit_bytes=config.scenario_pickle_hard_limit_bytes,
        summary_hard_limit_bytes=config.summary_hard_limit_bytes,
        mapping_hard_limit_bytes=config.mapping_hard_limit_bytes,
        preprocess=preprocess,
        **({"scenario_description": scenario_description} if writer_entry is None else {}),
        **convert_kwargs,
    )
    destination = tx.commit({
        "gate": "S",
        "pilot_manifest_sha256": config.pilot_manifest_sha256,
        "converter_entry": "scenarionet.converter.utils.write_to_directory",
    })
    coordinator.assert_writer_root_allocation_within_peak()
    return destination
