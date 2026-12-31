"""CL812 CLI: two scoring entries and a no-H5 assembly rehearsal."""
import argparse
import os
from pathlib import Path

from wfledger import scoring as stage
from wfledger.storage import file_sha, json_new, json_verified
import cl149_gate as gate

from f3_inputs import assemble, describe_certificate, require
from access_io import ROOT, inside, open_access, pinned, unlocks
from preconditions import check_preconditions, ledger_from
from registered_scores import Labels, ScoreFiles
from mtr_binding import CHECKPOINT, FORMAL, SEED


def event(dest, name, **fields):
    with (dest/'ORDER.jsonl').open('a', encoding='utf-8') as out:
        import json
        out.write(json.dumps(dict(stage=name, **fields), sort_keys=True)+'\n')
        out.flush()
        os.fsync(out.fileno())


def failure(dest, name, exc):
    import traceback
    last = traceback.extract_tb(exc.__traceback__)[-1]
    # Save the failing check, not representations of its inputs.
    json_new(dest/(name+'_FAILURE.json'), dict(status='failed', stage=name, error=type(exc).__name__,
             check=last.name, file=Path(last.filename).name, line=last.lineno,
             reason=str(exc) if isinstance(exc, (InjectedFailure,OSError)) else last.line))


class InjectedFailure(RuntimeError):
    pass


def persist_json(dest, backup, name, value):
    successes, failures = [], []
    for directory in (dest, backup):
        try:
            json_new(directory/name, value)
            successes.append(directory)
        except OSError as exc:
            failures.append(str(exc))
    if not successes:
        exc = OSError('both result commits failed')
        exc.in_memory_result = value
        raise exc
    return successes, failures


def run(mode, req):
    primary = Path(req['destination'])
    backup = Path(req['backup'])
    require(primary != backup, 'two independent result directories required')
    purpose = 'scoring' if mode == 'score' else 'minimum_usability_gate'
    formal = ledger_from(req['formal'], 'formal')
    synthetic = req['split'] == 'synthetic'
    if not synthetic:
        require(FORMAL is not None, 'no formal ledger of seed %d has been released to this bundle' % SEED)
        require(req['split']=='dev' and formal.header['model']['checkpoint_sha256'] == CHECKPOINT
                and formal.sha256==FORMAL, 'production requires the released formal ledger and checkpoint of seed %d' % SEED)
    elif mode=='a1':
        inside(primary,inside(req['run_root'],ROOT))
    require(synthetic or not (req.get('fault') or req.get('rehearsal_list')), 'rehearsal controls on dev')
    if mode == 'a1':
        es, elig, asm, _ = assemble(formal, req['cache'], pinned(req['f3_inputs']),
                                    rehearsal_list=req.get('rehearsal_list', False))
        primary.mkdir()
        json_new(primary/'A1.json', gate.rehearse(es, elig, asm))
        return
    root, unlock = unlocks(req, purpose)
    if synthetic:
        inside(primary, root)
        inside(backup, root)
    check_preconditions(req, formal, root, mode == 'score')
    inputs = pinned(req['f3_inputs'])
    options = dict(rehearsal_list=req.get('rehearsal_list', False))
    es, eligibility, asm, wid_map = assemble(formal, req['cache'], inputs, **options)
    a1 = pinned(req['a1'])
    require(asm['identities_sha256'] == a1['identities_sha256'] == req['identities_sha256'], 'A1 evaluation identities differ')
    if SEED == 20261006 and mode == 'f3' and req['split'] == 'dev' and 'windows' not in a1:
        require(len(asm['eval_list']) == 795, 'A1 matched window count differs')
    groups = pinned(req['groups'])
    require(set(groups) == {row['window_id'] for row in formal.windows} and len(set(groups.values())) == len(groups), 'group map incomplete or ambiguous')
    for meta in formal.windows:
        formal.read_predictions(meta)
    primary.mkdir()
    backup.mkdir()
    with open_access(req, purpose, unlock, groups, primary) as reader:
        if mode == 'f3':
            class F3Reader:
                gate = reader.gate
                def get(self, wid):
                    return reader.get(mapping[wid])
            mapping = {gate.wid_of(row): wid_map[gate.identity(row)] for row in asm['eval_list']}
            result, count = gate.run_gate(es, asm, F3Reader())
            metrics = result['minimum_usability_gate']
            out = dict(purpose=purpose, formal_sha256=formal.sha256, split=req['split'], passed=metrics['passed'],
                       identities_sha256=asm['identities_sha256'], read_windows=count, constructed=False,
                       rehearsal_list=options['rehearsal_list'], comparisons=metrics['comparisons'])
            persist_json(primary, backup, 'F3.json', out)
            return
        labels = Labels(reader, wid_map.values())
        formal_files = ScoreFiles()
        read = None
        if req.get('fault') in ('T6', 'decomposition'):
            require(synthetic, 'fault injection outside rehearsal')
            from rehearsal_faults import prediction_reader
            read = prediction_reader(formal, req['fault'], req['fault_window'])
        formal_files.collect(formal, labels, first=True, prediction_reader=read)
        if req.get('fault') == 'primary_write':
            # Occupy only the new run's primary formal directory; mkdir in the actual writer must fail.
            (primary/'formal').touch(exist_ok=False)
        good, failures = formal_files.commit(formal, [primary/'formal', backup/'formal'])
        formal_receipt = file_sha(good[0]/'RECEIPT.json')
        event(primary, 'formal_committed', receipt_sha256=formal_receipt, write_failures=failures)
        stage.radius_stage(primary, 'FORMAL_RADII', formal, good[0], labels.projected)
        event(primary, 'formal_radii_completed')
        try:
            if req.get('fault') == 'certificate_read':
                raise InjectedFailure('certificate read fault after formal commit')
            cert = ledger_from(req['certificate'], 'certificate')
            require([r['window_id'] for r in cert.windows] == list(labels.projected), 'certificate window support differs')
            cert_files = ScoreFiles()
            cert_files.collect(cert, labels, first=False)
            cert_good, cert_errors = cert_files.commit(cert, [primary/'certificate', backup/'certificate'])
            event(primary, 'certificate_committed', write_failures=cert_errors)
        except Exception as exc:
            failure(primary, 'CERTIFICATE', exc)
            failure(primary, 'CERTIFICATE_F3', exc)
            event(primary, 'certificate_failed', formal_receipt_sha256=formal_receipt)
            return
        try:
            if req.get('fault') == 'certificate_f3':
                raise InjectedFailure('certificate F3 fault after formal commit')
            ces, _, casm, cwid = assemble(cert, req['cache'], inputs, **options)
            require(cwid == wid_map and casm['identities_sha256'] == asm['identities_sha256'], 'certificate evaluation support differs')
            desc = describe_certificate(ces, casm, cwid, labels.raw)
            persist_json(primary, backup, 'CERTIFICATE_F3.json', dict(**desc, rehearsal_list=options['rehearsal_list']))
            event(primary, 'certificate_f3_committed')
        except Exception as exc:
            failure(primary, 'CERTIFICATE_F3', exc)
            event(primary, 'certificate_f3_failed')
        stage.radius_stage(primary, 'CERTIFICATE_RADII', cert, cert_good[0], labels.projected)


if __name__ == '__main__':
    cli = argparse.ArgumentParser()
    cli.add_argument('mode', choices=['a1', 'f3', 'score'])
    cli.add_argument('request')
    cli.add_argument('sha256')
    args = cli.parse_args()
    run(args.mode, json_verified(args.request, args.sha256))
