"""Unsigned PC hook only. No launcher, H5 open, model, release or label path.
For the original single controlled scoring context AFTER F3 and the original
preconditions. Do not call the old ScoreFiles.collect or score_window here.
The registered first-access timing for gains and any additional same-access
products must be settled before this narrower interface could be authorized.
"""
from wfledger.storage import canonical, file_sha, json_verified
from wfledger.scoring import loss_row
from registered_scores import Labels, ScoreFiles
from mtr_binding import SEED, CHECKPOINT, FORMAL
from preconditions import ledger_from
from f3_inputs import require
from scoring_entries import event, failure


def _scalars(ledger, labels, first):
    files = ScoreFiles()
    for meta in ledger.windows:
        wid = meta['window_id']
        gt = labels.read(wid) if first else labels.projected[wid]
        if wid in labels.errors:
            files.invalid.append(dict(window_id=wid, reason=labels.errors[wid]))
            continue
        if gt is None:
            window = dict(window_id=wid, scorable=False, reason='not all 30 scoring frames valid')
        else:
            prediction = ledger.read_predictions(meta)
            trajectory, probability, top = prediction
            require(meta['actions'][0]['kind'] == 'S0', 'native order')
            q0 = int(top[0])  # Each packing supplies its own unedited query.
            for i, action in enumerate(meta['actions']):
                loss, per_query = loss_row(trajectory[i], probability[i], gt, top[i], prediction.kept[i])
                if action['kind'] == 'R' and loss['top1'] != q0:
                    loss['native_winner_ade_mm'] = per_query[q0]
                row = dict(window_id=wid, action=action, input_sha256=meta['input_sha256'][i],
                           losses=loss)
                files.actions.write(canonical(row) + b'\n')
            window = dict(window_id=wid, scorable=True, vehicle_day=meta['vehicle_day'],
                          recording_id=meta['key']['recording_id'])
        files.windows.write(canonical(window) + b'\n')
    return files


def _commit(ledger, labels, primary, backup, role):
    files = _scalars(ledger, labels, role == 'formal')
    good, errors = files.commit(ledger, [primary / role, backup / role])
    path = good[0] / 'RECEIPT.json'
    digest = file_sha(path)
    receipt = json_verified(path, digest)
    require(receipt['ledger_sha256'] == ledger.sha256 and
            receipt['actions_sha256'] == file_sha(good[0] / 'ACTIONS.jsonl') and
            receipt['windows_sha256'] == file_sha(good[0] / 'WINDOWS.jsonl'), 'score readback')
    event(primary, role + '_committed', receipt_sha256=digest, write_failures=errors)
    require(receipt['status'] == 'passed', 'retain invalid-window disposition')
    return dict(path=str(path), sha256=digest)


def collect_in_original_access(formal, certificate_ref, reader, primary, backup):
    """Substitution boundary at scoring_entries.run's score branch only.
    Original caller owns signed range, two distinct output roots, admission,
    one-use reader and its final access log. Do not call on an S0-only grant.
    """
    require(SEED == 20261006 and FORMAL is not None and formal.sha256 == FORMAL and
            formal.header['packing'] == 'formal' and formal.header['scientific_ledger'] is True and
            formal.header['model']['seed'] == SEED and
            formal.header['model']['checkpoint_sha256'] == CHECKPOINT, '06 binding')
    labels = Labels(reader, ())  # No raw labels retained for later descriptions.
    first = _commit(formal, labels, primary, backup, 'formal')
    try:
        cert = ledger_from(certificate_ref, 'certificate')
        require(cert.header['model']['seed'] == SEED and
                cert.header['model']['checkpoint_sha256'] == CHECKPOINT and
                [w['window_id'] for w in cert.windows] == list(labels.projected), 'certificate support')
        second = _commit(cert, labels, primary, backup, 'certificate')
    except Exception as exc:
        failure(primary, 'CERTIFICATE', exc)
        event(primary, 'certificate_failed', formal_receipt_sha256=first['sha256'])
        raise
    return first, second


def native_from_committed_formal(entry, aggregator_ref):
    """Separate private reduction on the formal receipt only. No scale lock."""
    from delta_mtr_lock import verify_inputs, path_a, path_b, load_aggregator
    require(SEED == entry['seed'] == 20261006 and FORMAL is not None and
            entry['formal_sha256'] == FORMAL and entry['checkpoint_sha256'] == CHECKPOINT,
            '06 formal receipt only')
    verify_inputs(entry)
    a = path_a(entry, load_aggregator(aggregator_ref))
    b = path_b(entry)
    require(all(a[key] == b[key] for key in ('mean_mm', 'n_windows', 'n_recordings', 'n_days')),
            'native paths differ')
    return a
