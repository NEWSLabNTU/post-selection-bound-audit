"""CL1295 review copy. No CLI, no release anchor, no automatic retry.
The future site operator must bind the independent approvals and the actual
post-stop evidence OUTSIDE the child manifest. Only the coordinator is pinned
to that bundle. Order pins the unchanging child sources, never itself.
"""
from pathlib import Path
import hashlib, json, os, subprocess

RELEASE_SHA = None
FACTS_SHA = '0f29a4490c9153d7fb439c91b89d22799bf4e31f4a012b461d8a7c9a441c53e4'
PARENT_SHA = '395e93580bd427bb20a132c5bc4be8760cd467e46133edc32c6cfb58e70767f4'
EXACT_SHA = '88d94da377ca314d7682729debbd0a984a11239e4cc2729dd9cc301ab21d2a92'
PAIR = ('cl829-mtr-nuplan-s20261007-a0001', 'cl829-mtr-nuplan-s20261007-a0002')
BASIS = '一次事先安排的排程暂停'


def require(ok, field):
    if not ok:
        raise ValueError('HOLD ' + field)


def digest(path):
    h = hashlib.sha256()
    with Path(path).open('rb') as f:
        for block in iter(lambda: f.read(1 << 20), b''):
            h.update(block)
    return h.hexdigest()


def bound(ref):
    p = Path(ref['path'])
    require(p.is_absolute() and p.is_file() and p.resolve(strict=True) == p, 'file')
    require(digest(p) == ref['sha256'], p.name)
    return p


def load(ref):
    return json.loads(bound(ref).read_bytes())


def same_origin(parent, root, end, claim):
    cp = end['last_complete_checkpoint']
    accepted = end['controlled_stop']
    request = load(claim['request'])
    require(end['terminal_state'] == 'controlled_stopped' and end['target_epochs'] == 40
            and 0 < cp['epoch'] == end['completed_epochs'] == accepted['epoch'] < 40
            and end['saved_epochs'] == list(range(1, cp['epoch'] + 1)), 'cut')
    require(end['run_identity'] == parent == request['run_identity']
            and end['run_id'] == request['run_id'] and end['branch_id'] == request['branch_id']
            and accepted['effective'] is True and not accepted['problems']
            and accepted['control_path'] == claim['request']['path']
            and accepted['content_sha256'] == claim['request']['sha256']
            and accepted['request_id'] == request['request_id'], 'stop')
    lineage = bound(claim['lineage'])
    require(lineage == root / 'RUN_LINEAGE.jsonl', 'root')
    published = [r for r in map(json.loads, lineage.read_text().splitlines())
                 if r['kind'] == 'checkpoint_complete']
    require([r['epoch'] for r in published] == end['saved_epochs'], 'sequence')
    row = published[-1]
    keys = ('checkpoint_path','checkpoint_sha256','global_step','epoch')
    require({k: row[k] for k in keys} == cp and row['run_id'] == end['run_id']
            and row['root_id'] == parent and row['branch_id'] == end['branch_id']
            and row['publication']['sha_readback'] is True, 'tip')
    return dict(cp, run_id=row['run_id'], root_id=parent, branch_id=row['branch_id'])


def admit(watcher, bundle, approved):
    """Called under the original watcher lock. w.archived rechecks both copies."""
    w, (old, new) = watcher, PAIR
    require(w.facts_sha == FACTS_SHA and w.f == load(bundle['facts'])
            and bundle['facts']['sha256'] == FACTS_SHA, 'original facts')
    require(w.ident(1) == old and w.ident(2) == new and w.nas_ok(), 'host')
    require(load(bundle['watch_end'])['outcome'] == 'STOPPED_BY_FILE'
            and bound(bundle['watch_end']) == w.state / 'WATCH_DONE.json'
            and (w.state / 'STOP').is_file(), 'watch handoff')
    require(not list(w.state.glob('claim_a*.json')) and not w.seed_processes(1)
            and not w.seed_processes(2), 'mutual exclusion')
    require(load(bundle['terminal'])['rc'] == 12
            and bound(bundle['terminal']) == w.job(1) / 'terminal.json', 'runner')
    root = w.runs / old
    require(list((root / 'runs').glob('*/run_end_record.json')) == [bound(bundle['end'])], 'end')
    parent = load(approved['parent_config'])
    require(approved['parent_config'] == w.config and w.config['sha256'] == PARENT_SHA
            and bundle['request']['path'] == parent['fields']['controlled_stop']['value']['control_path'], 'parent')
    origin = same_origin(old, root, load(bundle['end']), bundle)
    require(approved['origin'] == origin and approved['archive'] == w.archived(origin)
            and approved['cause'] == BASIS and approved['evidence'] == bundle['request']
            and (approved['failed_attempt'], approved['attempt']) == (1,2), 'order')
    for role in ('pause_signature','resume_signature','rehearsal_signature','release_A','release_B',
                 'parent_settled','gpu_return','layout'):
        bound(bundle[role])  # independent disposition required before issuing external release
    require(approved['layout'] == bundle['layout'] and approved['resume_number'] == 1, 'layout')
    fixed = w.f.copy()
    for name in ('derive','derive_sha256','entry_resume','entry_resume_sha256','launch_entry'):
        fixed[name] = approved['facts'][name]
    require(approved['facts'] == fixed and fixed['entry_resume_sha256']['exact.py'] == EXACT_SHA, 'entry')
    require(Path(fixed['launch_entry']) == Path(fixed['entry_resume']) / 'entry_launcher.py'
            and digest(fixed['derive']) == fixed['derive_sha256'], 'derive')
    require(not any(os.path.lexists(p) for p in (w.job(2), w.runs/new, w.ctrl/'resume_a0002',
            w.ctrl/'resume_a0002'/'controlled_stop.json')), 'occupied')
    require(w.card_idle()[0], 'card')
    return fixed


def resume_once(bundle_ref, watcher, render_launcher):
    """Review only. No model import in this parent. No watcher takeover on failure."""
    require(RELEASE_SHA is not None and bundle_ref['sha256'] == RELEASE_SHA, 'unsigned')
    import fcntl
    bundle = load(bundle_ref)
    order_ref = bundle['approved_order']
    order = load(order_ref)
    w = watcher
    with (w.state / 'lock').open('r+b') as lock:
        fcntl.flock(lock, fcntl.LOCK_EX | fcntl.LOCK_NB)
        f = admit(w, bundle, order)
        folder = w.ctrl / 'resume_a0002'
        claim = w.state / 'claim_a0002.json'
        with claim.open('x') as h:
            json.dump(dict(attempt=PAIR[1], origin=order['origin'], cause=BASIS,
                           release=bundle_ref, order=order_ref), h)
            h.flush()
            os.fsync(h.fileno())
        folder.mkdir(mode=0o700)
        actual = folder / 'order.json'
        with actual.open('xb') as h:
            h.write(bound(order_ref).read_bytes())
        require(digest(actual) == order_ref['sha256'], 'issued order')
        w.record('scheduled_resume_claimed', claim=str(claim), order=order_ref, release=bundle_ref)
        p = subprocess.run([f['python'],'-B',f['derive'],'--order',str(actual)], cwd=folder,
                           env=dict(os.environ, CUDA_VISIBLE_DEVICES='', PYTHONDONTWRITEBYTECODE='1',
                                    CL1295_ORDER=order_ref['sha256']),
                           capture_output=True, text=True)
        with (folder/'derive_out.txt').open('x') as h:
            h.write(p.stdout+'\n'+p.stderr)
        line, = [s for s in p.stdout.splitlines() if s.startswith('DERIVED ')]
        require(p.returncode == 0, 'derive')
        config = json.loads(line[8:])['config']
        child = load(config)['fields']
        require(child['controlled_stop']['value']['control_path'] == str(folder/'controlled_stop.json')
                and child['run_identity']['value'] == PAIR[1], 'child')
        require(digest(f['launcher']) == f['launcher_sha256'], 'template')
        source = render_launcher(Path(f['launcher']).read_text(), f, 2, config['path'], config['sha256'], order['origin'])
        # Keep the historical request. Its digest is evidence. The child's path must be empty.
        guard = "if (CTRL/'controlled_stop.json').exists():"
        check = ("if hashlib.sha256((CTRL/'controlled_stop.json').read_bytes()).hexdigest() != "
                 + repr(bundle['request']['sha256']) + " or os.path.lexists(" + repr(str(folder/'controlled_stop.json')) + "):")
        require(source.count(guard) == 1 and source.count('env=dict(os.environ)') == 1, 'guard')
        source = source.replace(guard, check).replace('env=dict(os.environ)',
                 'env=dict(os.environ, CL1295_ORDER='+repr(order_ref['sha256'])+')')
        script = folder/'launch_07_a0002.py'
        with script.open('x') as h:
            h.write(source)
        require(not w.seed_processes(1) and not w.seed_processes(2) and w.card_idle()[0]
                and w.nas_ok() and digest(script) == hashlib.sha256(source.encode()).hexdigest(), 'handoff')
        # Run attached to the exclusive coordinator. Terminal comes from the actual trainer.
        job = w.job(2)
        job.mkdir(mode=0o700)
        with (job/'runner.log').open('xb') as log:
            q = subprocess.run(['/usr/bin/python3','-I','-S','-B',str(script),'run'],
                               cwd=w.ctrl, stdout=log, stderr=subprocess.STDOUT)
        terminal = json.loads((job/'terminal.json').read_bytes())
        w.record('scheduled_resume_terminal', runner_rc=q.returncode, terminal=terminal,
                 claim=str(claim), config=config, launcher_sha256=digest(script))
        require(q.returncode == terminal['rc'] == 0, 'terminal')
        return terminal  # separate completion and lineage review still required


if __name__ == '__main__':
    raise SystemExit('Unsigned CL1295 draft')
