"""Custodian entry for the approved third-S0 memory-only branch."""

from autobot_parent_29i import run_exclusive
from autobot_source_29i_r2 import make_reader


def run_autobot_rebuilt(attempt, config_raw, manifest_raw, grant_raw, expected_grant_sha,
                        frozen_cl298, selection, common):
    reader = make_reader(config_raw, manifest_raw, grant_raw, expected_grant_sha, frozen_cl298=frozen_cl298)
    run_exclusive(attempt, reader, selection, common)
