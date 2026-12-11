"""Rehearsal serial control policy. Callbacks own the future host-specific process and receipt bindings."""
PHASES = ('20261006', '20261007', '20261008', 'joint')


def run_sequence(preflight, run_one, record):
    """Run the whole ordered sequence once, stopping at the first failed administrative check."""
    for phase in PHASES:
        record('preflight', phase)
        if preflight(phase) is not True:
            record('stop_preflight', phase)
            return False
        record('will_start', phase)
        result = run_one(phase)
        record('exit', phase, result)
        if (result['exit_code'] != 0 or result['state'] != 'complete' or result['manifest_mismatches'] != 0
                or result['access_lines'] != (0 if phase == 'joint' else 1)
                or result['max_rss_kib'] <= 0):
            record('stop_phase', phase)
            return False
    return True
