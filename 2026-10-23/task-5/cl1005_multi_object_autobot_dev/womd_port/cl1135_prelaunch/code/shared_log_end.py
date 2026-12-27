"""Append the END line of the one WOMD multi-object opening to the shared access log on the PC (dispatch CL1135, P-9).
usage: python -B shared_log_end.py LOG END_FACTS.json FINAL_RECORD.json|- [HEADING]
END_FACTS.json is written by the launcher; FINAL_RECORD is the fetched DONE.json or STOP.json ('-' if the run left none).
Same append rules as shared_log_start.py, which must lie beside this file."""
import datetime
import hashlib
import json
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from shared_log_start import PURPOSE, append, mine, no  # noqa: E402


def main():
    if len(sys.argv) not in (4, 5):
        no('arguments: LOG END_FACTS.json FINAL_RECORD.json|- [HEADING]')
    log, facts, final = sys.argv[1:4]
    heading = sys.argv[4] if len(sys.argv) == 5 else ''
    if not os.path.isfile(log) or '\n' in heading:
        no('log absent or heading with a line break')
    with open(facts, encoding='utf-8') as f:
        e = json.load(f)
    if (final == '-') != (e['final_record'] is None):
        no('the final record given does not match END_FACTS.json')
    if final == '-':                                     # killed or never created its run folder
        d = {'outcome': 'stopped', 'stage': 'unknown, no final record', 'label_openings': int(e['access_record_sha256'] is not None)}
    else:
        with open(final, 'rb') as f:
            b = f.read()
        if hashlib.sha256(b).hexdigest() != e['final_record_sha256']:
            no('digest of the final record')
        d = json.loads(b)
        if d['exit_code'] != e['exit_code'] or (d['outcome'] == 'complete') != (e['exit_code'] == 0):
            no('exit codes differ')
        for k in ('main', 'descriptive'):
            if d['results'].get('RESULTS_%s.json' % k.upper()) != e['results_%s_sha256' % k]:
                no('result digests differ')
    with open(log, 'rb') as f:
        kinds = mine(f.read(), PURPOSE)
    if kinds.count('start') != kinds.count('end') + 1:
        no('no open start line of this purpose')
    line = json.dumps({
        'kind': 'end', 'time': datetime.datetime.now().astimezone().isoformat(timespec='seconds'), 'purpose': PURPOSE, 'exit_code': e['exit_code'],
        'outcome': d['outcome'], 'stage': d.get('stage', 'finish'), 'label_openings': d['label_openings'],
        'results_main_sha256': e['results_main_sha256'], 'results_descriptive_sha256': e['results_descriptive_sha256'],
        'server_log_sha256': e['server_log_sha256'], 'access_record_sha256': e['access_record_sha256'], 'rerun': 'none; labels are not reopened'}, ensure_ascii=False)
    return append(log, line, heading)


if __name__ == '__main__':
    sys.exit(main())
