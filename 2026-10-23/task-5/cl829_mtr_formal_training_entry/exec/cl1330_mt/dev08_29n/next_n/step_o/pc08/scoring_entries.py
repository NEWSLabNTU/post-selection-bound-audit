"""PC review candidate, dev08 F3 only. Site release bindings are absent."""
import os
from pathlib import Path

from wfledger.storage import file_sha, json_new, json_verified
import cl149_gate as gate

from f3_inputs import assemble, require
from access_io import inside, open_access, pinned, unlocks
from boundary08 import BeforeRead
from preconditions import check_preconditions, ledger_from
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


def run(mode, req, *, prior):
    observe08 = BeforeRead(mode, req, prior)
    from mtr_binding import ROOT, REAL_H5, REAL_SHA
    if observe08 is not None:
        require(mode == 'f3' and req['split'] == 'dev', '08 observer scope')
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
    require(synthetic or not (req.get('fault') or req.get('rehearsal_list')), 'rehearsal controls on dev')
    if observe08 is not None:
        import mtr_binding
        observe08.entry(formal, mtr_binding)
    root, unlock = unlocks(req, purpose)
    if synthetic:
        inside(primary, root)
        inside(backup, root)
    check_preconditions(req, formal, root, mode == 'score')
    inputs = pinned(req['f3_inputs'])
    options = dict(rehearsal_list=req.get('rehearsal_list', False))
    if observe08 is not None:
        options['observe08'] = observe08
    es, eligibility, asm, wid_map = assemble(formal, req['cache'], inputs, **options)
    a1 = pinned(req['a1'])
    require(asm['identities_sha256'] == a1['identities_sha256'] == req['identities_sha256'],
            'A1 evaluation identities differ')
    groups = pinned(req['groups'])
    require(set(groups) == {row['window_id'] for row in formal.windows}
            and len(set(groups.values())) == len(groups), 'group map incomplete or ambiguous')
    if observe08 is not None:
        observe08.match(formal, req, inputs, asm, wid_map, a1, groups)
    for meta in formal.windows:
        formal.read_predictions(meta)
    mapping = {gate.wid_of(row): wid_map[gate.identity(row)] for row in asm['eval_list']}
    observe08.before_open(mapping, wid_map, groups)
    primary.mkdir()
    backup.mkdir()
    with open_access(req, purpose, unlock, groups, primary) as reader:
        if mode == 'f3':
            class F3Reader:
                gate = reader.gate
                def get(self, wid):
                    return reader.get(mapping[wid])
            result, count = gate.run_gate(es, asm, F3Reader())
            metrics = result['minimum_usability_gate']
            out = dict(purpose=purpose, formal_sha256=formal.sha256, split=req['split'], passed=metrics['passed'],
                       identities_sha256=asm['identities_sha256'], read_windows=count, constructed=False,
                       rehearsal_list=options['rehearsal_list'], comparisons=metrics['comparisons'])
            persist_json(primary, backup, 'F3.json', out)
            return


def checked_dev08(request_path, request_sha256, *, prior):
    from mtr_binding import ROOT, REAL_H5, REAL_SHA
    return run("f3", json_verified(request_path, request_sha256), prior=prior)
