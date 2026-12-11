"""Bring the PC live pointer CURRENT_WOMD_241_NAS.json up to the server pointer written by the auto-resume supervisor.

Reads the CL829_AUTO_STATUS line of a saved status call (deploy/status_auto_resume_r1.sh through ssh_log.py), keeps
a byte copy of the PC pointer, and updates the same fields update_pointer_a0012.py updated by hand. Does nothing if
the server pointer is absent or names the attempt the PC pointer already names.

usage: python -B sync_pc_pointer.py --status-stdout PATH [--pointer PATH] [--records DIR]
  defaults: --pointer T5/cl829_mtr_formal_training_entry/exec/CURRENT_WOMD_241_NAS.json,
            --records T5/cl829_auto_resume_prelaunch/pointer_sync
"""
import argparse, hashlib, json
from datetime import datetime, timezone
from pathlib import Path

HERE = Path(__file__).resolve().parent
T5 = HERE.parents[1]


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--status-stdout', required=True)
    ap.add_argument('--pointer', default=str(T5 / 'cl829_mtr_formal_training_entry/exec/CURRENT_WOMD_241_NAS.json'))
    ap.add_argument('--records', default=str(T5 / 'cl829_auto_resume_prelaunch/pointer_sync'))
    a = ap.parse_args()
    stdout = Path(a.status_stdout)
    line, = [l for l in stdout.read_text(encoding='utf-8').splitlines() if l.startswith('CL829_AUTO_STATUS ')]
    status = json.loads(line.split(' ', 1)[1])
    cur = status.get('current')
    pointer = Path(a.pointer)
    raw_old = pointer.read_bytes()
    old = json.loads(raw_old)
    if not cur:
        print('no server pointer yet (no automatic resume has happened); PC pointer unchanged')
        return
    if cur['active_attempt'] == old['active_attempt']:
        print('PC pointer already names', old['active_attempt'], '; unchanged')
        return
    records = Path(a.records)
    records.mkdir(exist_ok=True)
    tag = cur['active_attempt'].rsplit('-', 1)[1]
    with (records / ('CURRENT_WOMD_241_NAS.before_%s.json' % tag)).open('xb') as f:
        f.write(raw_old)
    new = dict(old)
    new.update({
        'active_attempt': cur['active_attempt'], 'active_training_pid': cur['active_training_pid'],
        'server_serial_pid': cur['server_serial_pid'], 'server_package_root': cur['server_package_root'],
        'server_work_root': cur['server_work_root'], 'status': cur['status'], 'observed_utc': cur['observed_utc'],
        'last_complete_checkpoint': cur['last_complete_checkpoint'], 'last_complete_epoch': cur['last_complete_epoch'],
        'last_failure': cur['last_failure'], 'historical_attempts_preserved': cur['historical_attempts_preserved'],
        'nas_new_publisher_production_publications_observed': cur['nas_archive_epochs_observed'],
        'verified_last_step': cur['verified_last_step'], 'status_disposition': cur['resume_record'],
        'status_readback': str(stdout), 'eta_stale_reason': 'Automatic resume by the signed supervisor; recompute from complete resumed production epochs.'})
    text = json.dumps(new, indent=2, sort_keys=True, ensure_ascii=False) + '\n'
    pointer.write_bytes(text.encode('utf-8'))
    note = {'observed_utc': datetime.now(timezone.utc).isoformat(), 'status_stdout': str(stdout),
            'status_stdout_sha256': hashlib.sha256(stdout.read_bytes()).hexdigest(),
            'pointer_before_sha256': hashlib.sha256(raw_old).hexdigest(), 'pointer_after_sha256': hashlib.sha256(text.encode()).hexdigest(),
            'changed': sorted(k for k in new if new[k] != old.get(k))}
    with (records / ('POINTER_SYNC_%s.json' % tag)).open('x', encoding='utf-8') as f:
        json.dump(note, f, indent=2, sort_keys=True)
    print(json.dumps(note, sort_keys=True))


if __name__ == '__main__':
    main()
