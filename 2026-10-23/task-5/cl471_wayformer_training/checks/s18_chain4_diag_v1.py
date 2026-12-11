"""Diagnostic for the differing item of records/s18_chain4_checker_refuses_1.txt.  Raw values only, from the run's own saved watch log."""
import json
import pathlib
H = pathlib.Path(__file__).resolve().parent.parent
for name in ('s18_chain4_checker_refuses_1', 's18_chain4_freeze_fails_1'):
    for line in (H / 'records' / name / 'watch.log').read_text(encoding='utf-8').splitlines():
        if line.startswith('ROUND '):
            r = json.loads(line[6:])
            d = r.get('data') or {}
            print('%s seq=%s last=%r log_last_epoch=%r loop_errors=%r alert_lines=%r' % (name, r['seq'], d.get('last'), d.get('log_last_epoch'),
                                                                                        d.get('loop_errors'), d.get('alert_lines')))
