"""Exclusive single-cell AutoBot entry using the common four-world computation and meter."""

import json
import os
from dataclasses import dataclass
from datetime import datetime, timezone
from pathlib import Path

from autobot_actions_29i import fit_actions
from autobot_p12 import need
from autobot_source_29i import make_reader


@dataclass(frozen=True)
class CommonRun:
    four: object
    view: object
    generate: object
    combiner: object
    downstream: object
    publish: object


def write_new(path, record):
    with path.open('x', encoding='utf-8', newline='\n') as output:
        output.write(json.dumps(record, sort_keys=True, separators=(',', ':')) + '\n')
        output.flush()
        os.fsync(output.fileno())


def now():
    return datetime.now(timezone.utc).isoformat(timespec='seconds')


def run_exclusive(attempt, read_cell, selection, common):
    """Take the supplied new attempt location once, then run the original common meter.

    The approved caller supplies the exact attempt location, the bound reader, the
    original selection functions and the common engine/aggregate publication hooks.
    This function accepts no CLI, remote credentials, other cell or input mode.
    """
    attempt = Path(attempt)
    need(attempt.is_absolute() and attempt.parent.resolve(strict=True) == attempt.parent, 'attempt_location')
    need(common.view.cell == 'AutoBot' and common.view.name == 'F0', 'common_auto_bot')
    need(all(callable(fn) for fn in (read_cell, common.four, common.generate,
                                    common.combiner, common.downstream, common.publish)), 'entry_callbacks')
    attempt.mkdir(mode=0o700)
    write_new(attempt / 'START.json', {'cell': 'AutoBot', 'pid': os.getpid(), 'time': now()})
    stats = {}
    sidecar = None

    def supply():
        nonlocal sidecar
        need(sidecar is None, 'cell_already_supplied')
        all_windows, sidecar = read_cell()
        need(all_windows['cell'] == 'AutoBot' and all_windows['axis'] == common.view.axis
             and all_windows['columns'] == common.view.columns, 'common_view_binding')
        return all_windows

    def fit(cell, bank):
        need(sidecar is not None, 'fit_before_read')
        return fit_actions(cell, bank, sidecar, selection).blocks

    outcome = 'failed'
    try:
        result = common.four(supply, common.view, common.generate, fit,
                             common.combiner, common.downstream, stats)
        common.publish(result)
        outcome = 'complete'
    finally:
        write_new(attempt / 'END.json', {'cell': 'AutoBot', 'pid': os.getpid(), 'time': now(),
                                         'status': outcome, 'meter': stats})


def run_autobot(attempt, config_raw, manifest_raw, grant_raw, expected_grant_sha, selection, common):
    """Custodian entry after separate site authorization and source admission."""
    reader = make_reader(config_raw, manifest_raw, grant_raw, expected_grant_sha)
    run_exclusive(attempt, reader, selection, common)
