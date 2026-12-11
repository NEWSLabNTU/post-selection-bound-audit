"""CL471 supplement 05 rehearsal child: the real train_entry (formal, train) through every refusal point and the budget reservation
(guard.open -> LocalBudgetBackend.open_run, where the missing write domain stops v2), and no further: no output root, no Trainer, no step,
no checkpoint.  formal-s20261006-v1 reports 'finished' only so that the daemon takes its third-seed path."""
import os
import sys

sys.path.insert(0, os.getcwd())
import train_entry


def stop(*a):
    values, state = a[1], a[12]
    status = 'finished' if values['run_identity'] == 'formal-s20261006-v1' else 'rehearsal_stopped_after_reservation'
    return {'status': status, 'rehearsal': True, 'reserved': state['reservation'], 'roots': len(values['train_roots']),
            'records': sum(r['h_count'] for r in values['train_roots']), 'output_root_exists': os.path.lexists(values['output_dir'])}


train_entry._reserved_run = stop
sys.exit(train_entry.main(sys.argv[1:]))
