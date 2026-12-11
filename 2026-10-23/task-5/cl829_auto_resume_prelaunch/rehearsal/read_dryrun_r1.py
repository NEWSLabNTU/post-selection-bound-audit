"""Read the saved stdout of deploy/dryrun_replay_a0011_r1.sh (one ssh_log call) and judge it against fixed expectations.

usage: python -I -S -B read_dryrun_r1.py --stdout SSH_LOG_STDOUT --build BUILD_ROOT [--mutate FIELD]
Expectations come from BUILD_ROOT/out/INIT_production_a0012.json (a0011 facts, built from #6181/#6179) and
INIT_dryrun_a0011.json (a0011 binding). --mutate flips one field of the parsed report first (must-fail check of this
reader). Prints CHECK lines and RESULT PASS/FAIL; writes nothing.
"""
import argparse
import json
from pathlib import Path

PS = 'ps -o pid,etime,ni,rss,args -u thsxw'


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--stdout', required=True)
    ap.add_argument('--build', required=True)
    ap.add_argument('--mutate')
    a = ap.parse_args()
    text = Path(a.stdout).read_text(encoding='utf-8')
    stop = [l for l in text.splitlines() if l.startswith('CL829_AUTO_DRYRUN_STOP ')]
    lines = [l for l in text.splitlines() if l.startswith('CL829_AUTO_DRYRUN ')]
    build = Path(a.build)
    prod = json.loads((build / 'out/INIT_production_a0012.json').read_bytes())
    dry = json.loads((build / 'out/INIT_dryrun_a0011.json').read_bytes())
    checks = {}
    checks['one report line, no Stop line'] = len(lines) == 1 and not stop
    checks['END marker'] = 'CL829_AUTO_DRYRUN_END' in text
    if stop:
        print('STOP', stop[0][:2000])
    r = json.loads(lines[0].split(' ', 1)[1]) if len(lines) == 1 else {}
    if a.mutate:
        r[a.mutate] = not r.get(a.mutate) if isinstance(r.get(a.mutate), bool) else 'MUTATED'
    want = prod['previous_failure']
    facts = r.get('facts', {})
    checks['serial_exit is the seed-06 preserve message'] = r.get('serial_exit_is_seed06_preserve') is True
    checks['a0011 driver and child gone'] = r.get('driver_and_child_gone') is True
    for key in ('run_id', 'completed_epochs', 'global_step', 'checkpoint_sha256', 'config_sha256', 'receipt_sha256', 'last_step'):
        checks['fact %s equals build' % key] = facts.get(key) == want.get(key)
    checks['fact driver_sha256 equals a0011 binding'] = facts.get('driver_sha256') == dry['current']['driver_sha256']
    checks['nas archive epochs include 26, 27'] = {26, 27} <= set(facts.get('nas_archive_epochs', []))
    for key in ('prepare_equals_server_copy', 'driver_equals_server_copy', 'read_current_equals_manual',
                'launch_equals_manual', 'verify_equals_manual', 'launch_verify_equals_manual'):
        checks[key] = r.get(key) is True
    checks['document_check PASS'] = r.get('document_check') == 'PASS'
    diff = r.get('stage_diff') or []
    body = [l for l in diff if l[:1] in '+-' and not l.startswith(('+++', '---'))]
    checks['stage differs from manual only by the ps line'] = r.get('stage_equals_manual') is False and len(body) == 1 and body[0].startswith('+' + PS)
    for name, ok in checks.items():
        print('CHECK %s %s' % ('PASS' if ok else 'FAIL', name))
    print('INFO python %s; running attempt %s; new documents %s' % (r.get('python'), json.dumps(r.get('running_attempt')),
                                                                     json.dumps(r.get('new_documents_sha256'), sort_keys=True)))
    print('RESULT %s %d/%d' % ('PASS' if all(checks.values()) else 'FAIL', sum(checks.values()), len(checks)))


if __name__ == '__main__':
    main()
