#!/usr/bin/env python3
"""CL v0.94 RUN_LINEAGE.jsonl: append-only records and the mechanical checker (approval note 15-16; rulings 23:20, 23:24, 23:36).

Two relations are kept apart on every checkpoint line (1417 lines 15-18):
  prev_same_branch  the previous completed checkpoint on this branch (null on the branch's first line)
  resume_origin     the checkpoint this run resumed from (null on a run that started fresh)
Every resume opens a new branch, so the main chain walks prev_same_branch inside a branch and crosses to
resume_origin only at the branch's first line, where the junction is checked.  A rollback therefore keeps the epochs
up to the origin and leaves the abandoned branch's later epochs out.

Running checks ask only for a complete prefix 1..k; the 1-100 requirement applies when a candidate set is frozen.
The main chain comes from the last leaf_decision line, never from file times or a per-line flag.

Under ledger direction A each run has its own root, so a resume crosses roots.  A parent reference binds run, branch, epoch,
checkpoint SHA and root identity, and only explicitly bound roots are read: never a same-named path, never a directory search.
A completion line is not a pass.  A candidate also needs its publication evidence: the root's budget log must show the
post-save and post-completion checks passing for that very SHA.  A chain row from an earlier root also needs a current pass in
the verification records.

usage:
  lineage_check.py check --bound-roots ROOTS.json --stage running|final [--verify-files] [--verification V.json]
  lineage_check.py decide-leaf --bound-roots ROOTS.json --lineage F --leaf-sha S --basis initial|recovery --reason-code C [--reason-text T]
  lineage_check.py freeze --bound-roots ROOTS.json --lineage F --out CANDIDATES.json [--verification V.json]

ROOTS.json lists {root_id, path, lineage_sha256} parents first; V.json is {bindings, approved_rule_version, final_root_id}."""
import argparse
import hashlib
import json
import os
import re
import sys

import entry_verification

LINEAGE_FILE = 'RUN_LINEAGE.jsonl'
REQUIRED_EPOCHS = 150  # CL471
FORBIDDEN_FIELDS = {'is_main', 'main', 'main_chain', 'on_main_chain', 'selected', 'is_best', 'best'}
KINDS = {'run_start', 'checkpoint_complete', 'leaf_decision', 'candidate_freeze'}
DEV_BASIS_RE = re.compile(r'(^|[^a-z])(dev|val|validation|brier|minade|minfde|miss_rate|best_score)([^a-z]|$)', re.I)
REF_KEYS = {'checkpoint_sha256', 'epoch', 'branch_id'}
ORIGIN_KEYS = REF_KEYS | {'run_id', 'root_id'}
CHECKPOINT_KEYS = {'kind', 'run_id', 'root_id', 'branch_id', 'epoch', 'global_step', 'checkpoint_path', 'checkpoint_sha256',
                   'prev_same_branch', 'resume_origin', 'publication'}


class LineageError(RuntimeError):
    pass


def sha256_file(path):
    digest = hashlib.sha256()
    with open(path, 'rb') as handle:
        for block in iter(lambda: handle.read(1 << 20), b''):
            digest.update(block)
    return digest.hexdigest()


def append_line(path, row):
    """One complete line per write, flushed and fsynced; the file is never rewritten."""
    data = (json.dumps(row, sort_keys=True, ensure_ascii=False, separators=(',', ':')) + '\n').encode('utf-8')
    with open(path, 'ab') as handle:
        handle.write(data)
        handle.flush()
        os.fsync(handle.fileno())


def load_lines(path):
    if not os.path.exists(path):
        return []
    rows = []
    with open(path, 'rb') as handle:
        data = handle.read()
    if data and not data.endswith(b'\n'):
        raise LineageError('last line of %s is incomplete' % path)
    for number, raw in enumerate(data.decode('utf-8').splitlines(), 1):
        try:
            row = json.loads(raw)
        except ValueError as exc:
            raise LineageError('line %d is not JSON: %s' % (number, exc))
        if not isinstance(row, dict) or row.get('kind') not in KINDS:
            raise LineageError('line %d has unknown kind' % number)
        row['_line'] = number
        rows.append(row)
    return rows


def checkpoints(rows):
    return [r for r in rows if r['kind'] == 'checkpoint_complete']


def _under(root, path):
    base = os.path.normcase(os.path.abspath(root))
    full = os.path.normcase(os.path.abspath(path))
    return full.startswith(base + os.sep)


def load_bound_roots(bindings):
    """Merged view of exactly these roots, parents first; line numbers run across them so a reference can only point back.

    Each binding is {root_id, path, lineage_sha256}.  The lineage is <path>/RUN_LINEAGE.jsonl and each run's budget log is
    <path>/runs/<run_id>/budget_log.jsonl; nothing else is opened and no directory is listed."""
    rows, budget_rows, seen, problems = [], {}, set(), []
    for binding in bindings:
        root_id, root = binding['root_id'], binding['path']
        if root_id in seen:
            raise LineageError('root %s is bound twice' % root_id)
        seen.add(root_id)
        path = os.path.join(root, LINEAGE_FILE)
        if not os.path.exists(path) or sha256_file(path) != binding['lineage_sha256']:
            raise LineageError('lineage of root %s does not match its bound SHA' % root_id)
        offset = len(rows)
        for row in load_lines(path):
            row['_line'] += offset
            row['_root_id'] = root_id
            if row['kind'] in ('run_start', 'checkpoint_complete') and row.get('root_id') != root_id:
                problems.append('line %d: names root %r inside bound root %s' % (row['_line'], row.get('root_id'), root_id))
            if row['kind'] == 'checkpoint_complete' and not _under(root, str(row.get('checkpoint_path'))):
                problems.append('line %d: checkpoint path is outside its bound root %s' % (row['_line'], root_id))
            if row['kind'] == 'run_start':
                log = os.path.join(root, 'runs', str(row.get('run_id')), 'budget_log.jsonl')
                if os.path.exists(log):
                    with open(log, encoding='utf-8') as handle:
                        budget_rows[row['run_id']] = [json.loads(line) for line in handle]
            rows.append(row)
    return {'rows': rows, 'budget_rows': budget_rows, 'roots': {b['root_id']: b for b in bindings}, 'problems': problems}


def publication_problems(row, budget_rows):
    """Why this completion line does not count.  The line alone proves nothing (23:14 point 2; 23:20 line 9)."""
    label = 'epoch %s of %s' % (row.get('epoch'), row.get('branch_id'))
    publication = row.get('publication')
    if not isinstance(publication, dict) or publication.get('sha_readback') is not True:
        return ['%s: no publication evidence on the completion line' % label]
    rows = [r for r in (budget_rows or {}).get(row.get('run_id')) or [] if r.get('checkpoint_sha256') == row.get('checkpoint_sha256')]
    problems = []
    for event in ('after_save', 'post_complete'):
        matching = [r for r in rows if r.get('event') == event]
        if len(matching) != 1 or matching[0].get('passed') is not True:
            problems.append('%s: budget log has no single passing %s for this SHA' % (label, event))
    return problems


def registered_reasons(rows):
    """Reasons are fixed by the first run_start line, before any choice exists; later runs cannot add one."""
    for row in rows:
        if row['kind'] == 'run_start':
            return list(row.get('recovery_reasons') or [])
    return []


def _ref_problem(ref, label, number, by_sha, keys=REF_KEYS):
    if not isinstance(ref, dict) or set(ref) != keys:
        return 'line %d: %s must carry %s' % (number, label, sorted(keys))
    target = by_sha.get(ref['checkpoint_sha256'])
    if target is None:
        return 'line %d: %s SHA %s is not a registered checkpoint' % (number, label, ref['checkpoint_sha256'])
    if target['epoch'] != ref['epoch'] or target['branch_id'] != ref['branch_id']:
        return 'line %d: %s does not match the registered line %d' % (number, label, target['_line'])
    if keys is ORIGIN_KEYS and (target['run_id'] != ref['run_id'] or target['root_id'] != ref['root_id']):
        return 'line %d: %s names another run or root than the registered line %d' % (number, label, target['_line'])
    if target['_line'] >= number:
        return 'line %d: %s points forward to line %d' % (number, label, target['_line'])
    return None


def _find_cycle(cps):
    by_sha = {r['checkpoint_sha256']: r for r in cps}
    state = {}

    def parents(row):
        for key in ('prev_same_branch', 'resume_origin'):
            ref = row.get(key)
            if isinstance(ref, dict) and ref.get('checkpoint_sha256') in by_sha:
                yield ref['checkpoint_sha256']

    for start in by_sha:
        if state.get(start):
            continue
        stack = [(start, parents(by_sha[start]))]
        state[start] = 1
        while stack:
            sha, it = stack[-1]
            for parent in it:
                if state.get(parent) == 1:
                    return parent
                if not state.get(parent):
                    state[parent] = 1
                    stack.append((parent, parents(by_sha[parent])))
                    break
            else:
                state[sha] = 2
                stack.pop()
    return None


def check_structure(rows):
    """Everything that must hold at any time, running or frozen; returns the list of problems."""
    problems = []
    for row in rows:
        bad = FORBIDDEN_FIELDS & set(row)
        if bad:
            problems.append('line %d: permanent main-chain flag refused: %s' % (row['_line'], sorted(bad)))
    cps = checkpoints(rows)
    by_sha, by_branch_epoch, last_on_branch = {}, {}, {}
    for row in cps:
        missing = CHECKPOINT_KEYS - set(row)
        if missing:
            problems.append('line %d: missing %s' % (row['_line'], sorted(missing)))
            continue
        sha = row['checkpoint_sha256']
        if sha in by_sha:
            problems.append('line %d: checkpoint SHA already registered on line %d' % (row['_line'], by_sha[sha]['_line']))
        by_sha.setdefault(sha, row)
        key = (row['branch_id'], row['epoch'])
        if key in by_branch_epoch:
            problems.append('line %d: epoch %d repeated on branch %s' % (row['_line'], row['epoch'], row['branch_id']))
        by_branch_epoch.setdefault(key, row)
    cycle = _find_cycle([r for r in cps if not CHECKPOINT_KEYS - set(r)])
    if cycle:
        problems.append('cycle through checkpoint %s' % cycle)
    origins = {}
    for row in cps:
        if CHECKPOINT_KEYS - set(row):
            continue
        number, branch, epoch, step = row['_line'], row['branch_id'], row['epoch'], row['global_step']
        if type(epoch) is not int or epoch < 1 or type(step) is not int or step < 0:
            problems.append('line %d: epoch and global_step must be valid integers' % number)
            continue
        prev, origin = row['prev_same_branch'], row['resume_origin']
        if branch in origins and origins[branch] != origin:
            problems.append('line %d: branch %s changed its resume_origin' % (number, branch))
        origins.setdefault(branch, origin)
        tip = last_on_branch.get(branch)
        if tip is None:
            if prev is not None:
                problems.append('line %d: first line of branch %s has a same-branch predecessor' % (number, branch))
            if origin is None:
                if epoch != 1:
                    problems.append('line %d: fresh branch %s starts at epoch %d' % (number, branch, epoch))
            else:
                issue = _ref_problem(origin, 'resume_origin', number, by_sha, ORIGIN_KEYS)
                if issue:
                    problems.append(issue)
                else:
                    source = by_sha[origin['checkpoint_sha256']]
                    if epoch != source['epoch'] + 1:
                        problems.append('line %d: junction skips from epoch %d to %d' % (number, source['epoch'], epoch))
                    if step <= source['global_step']:
                        problems.append('line %d: global_step %d does not advance past origin %d' % (number, step, source['global_step']))
        else:
            if prev is None:
                problems.append('line %d: branch %s lost its same-branch predecessor' % (number, branch))
            else:
                issue = _ref_problem(prev, 'prev_same_branch', number, by_sha)
                if issue:
                    problems.append(issue)
                elif prev['checkpoint_sha256'] != tip['checkpoint_sha256']:
                    problems.append('line %d: predecessor is not the previous line of branch %s' % (number, branch))
                if prev.get('branch_id') != branch:
                    problems.append('line %d: predecessor is on another branch' % number)
            if epoch != tip['epoch'] + 1:
                problems.append('line %d: epoch %d does not follow %d on branch %s' % (number, epoch, tip['epoch'], branch))
            if step <= tip['global_step']:
                problems.append('line %d: global_step %d does not advance past %d' % (number, step, tip['global_step']))
        last_on_branch[branch] = row
    problems.extend(_check_decisions(rows, by_sha))
    return problems


def _check_decisions(rows, by_sha):
    problems = []
    reasons = set(registered_reasons(rows))
    current, frozen = None, False
    for row in rows:
        number = row['_line']
        if row['kind'] == 'leaf_decision':
            if frozen:
                problems.append('line %d: leaf changed after the candidate freeze' % number)
            if row.get('leaf_checkpoint_sha256') not in by_sha:
                problems.append('line %d: leaf SHA is not a registered checkpoint' % number)
            text = ' '.join(str(row.get(k, '')) for k in ('reason_code', 'reason_text', 'basis'))
            if DEV_BASIS_RE.search(text) or any(DEV_BASIS_RE.search(k) for k in row if k != '_line'):
                problems.append('line %d: a leaf choice may not rest on dev scores' % number)
            if current is None:
                if row.get('basis') != 'initial':
                    problems.append('line %d: first decision must have basis initial' % number)
            elif row.get('leaf_checkpoint_sha256') != current:
                if row.get('basis') != 'recovery' or row.get('reason_code') not in reasons:
                    problems.append('line %d: changing the leaf needs a preregistered recovery reason' % number)
            current = row.get('leaf_checkpoint_sha256')
        elif row['kind'] == 'candidate_freeze':
            if frozen:
                problems.append('line %d: second candidate freeze' % number)
            frozen = True
            if row.get('leaf_checkpoint_sha256') != current:
                problems.append('line %d: freeze does not name the selected leaf' % number)
    return problems


def selected_leaf(rows):
    leaf = None
    for row in rows:
        if row['kind'] == 'leaf_decision':
            leaf = row['leaf_checkpoint_sha256']
    return leaf


def branch_tip(rows, branch_id):
    tip = None
    for row in checkpoints(rows):
        if row['branch_id'] == branch_id:
            tip = row
    return tip


def main_chain(rows, leaf_sha):
    """Walk back from the leaf; ascending result.  Raises rather than returning a partial chain silently."""
    by_sha = {r['checkpoint_sha256']: r for r in checkpoints(rows)}
    node = by_sha.get(leaf_sha)
    if node is None:
        raise LineageError('leaf %s is not a registered checkpoint' % leaf_sha)
    chain, seen = [], set()
    while node is not None:
        sha = node['checkpoint_sha256']
        if sha in seen:
            raise LineageError('cycle at %s' % sha)
        seen.add(sha)
        chain.append(node)
        ref = node['prev_same_branch'] if node['prev_same_branch'] is not None else node['resume_origin']
        if ref is None:
            break
        node = by_sha.get(ref['checkpoint_sha256'])
        if node is None:
            raise LineageError('chain broken: %s is not registered' % ref['checkpoint_sha256'])
    chain.reverse()
    return chain


def abandoned(rows, chain):
    kept = {r['checkpoint_sha256'] for r in chain}
    return [r for r in checkpoints(rows) if r['checkpoint_sha256'] not in kept]


def check_running_prefix(chain):
    """A run in progress must hold exactly epochs 1..k; k may be anything, including 1."""
    epochs = [r['epoch'] for r in chain]
    if epochs != list(range(1, len(epochs) + 1)):
        return ['completed epochs are not a prefix: %s' % epochs]
    return []


def check_final(chain):
    """Only a candidate freeze asks for 1-100, each exactly once."""
    epochs = [r['epoch'] for r in chain]
    missing = sorted(set(range(1, REQUIRED_EPOCHS + 1)) - set(epochs))
    extra = sorted(set(epochs) - set(range(1, REQUIRED_EPOCHS + 1)))
    repeated = sorted({e for e in epochs if epochs.count(e) > 1})
    problems = []
    if missing:
        problems.append('chain incomplete, not all %d: %d epochs missing, first %d' % (REQUIRED_EPOCHS, len(missing), missing[0]))
    if extra:
        problems.append('epochs outside 1-%d: %s' % (REQUIRED_EPOCHS, extra))
    if repeated:
        problems.append('epochs repeated on the chain: %s' % repeated)
    return problems


def candidate_list(chain):
    return [{'epoch': r['epoch'], 'checkpoint_sha256': r['checkpoint_sha256'], 'checkpoint_path': r['checkpoint_path'],
             'branch_id': r['branch_id'], 'run_id': r['run_id'], 'root_id': r['root_id']} for r in chain]


def candidate_sha256(candidates):
    return hashlib.sha256(json.dumps(candidates, sort_keys=True, separators=(',', ':'), ensure_ascii=False).encode('utf-8')).hexdigest()


def verify_files(chain, base=None):
    problems = []
    for row in chain:
        path = row['checkpoint_path'] if base is None else os.path.join(base, row['checkpoint_path'])
        if not os.path.exists(path):
            problems.append('epoch %d: file missing: %s' % (row['epoch'], path))
        elif sha256_file(path) != row['checkpoint_sha256']:
            problems.append('epoch %d: SHA differs from the lineage line: %s' % (row['epoch'], path))
    return problems


def unregistered_files(rows, directory):
    """Files in the checkpoint directory that no line names: reported, and never part of an evaluation set."""
    known = {os.path.normcase(os.path.basename(r['checkpoint_path'])) for r in checkpoints(rows)}
    if not os.path.isdir(directory):
        return []
    return sorted(n for n in os.listdir(directory) if os.path.normcase(n) not in known)


def candidate_problems(chain, budget_rows, verification=None):
    """Every candidate: publication evidence.  Every candidate from an earlier root: a current pass (23:24, 23:36).

    verification = {records, approved_rule_version, final_root_id}.  Without it a chain from one root still works; a chain that
    crosses roots does not."""
    problems = []
    for row in chain:
        problems.extend(publication_problems(row, budget_rows))
    final_root = verification['final_root_id'] if verification else (chain[-1]['root_id'] if chain else None)
    for row in chain:
        if row['root_id'] == final_root:
            continue
        if verification is None:
            problems.append('epoch %d comes from root %s and no verification records are bound' % (row['epoch'], row['root_id']))
            continue
        result = entry_verification.current_result(verification['records'], row['root_id'], row['checkpoint_sha256'],
                                                   verification['approved_rule_version'])
        if not result['usable']:
            problems.append('epoch %d in root %s has no usable pass: %s %s' % (row['epoch'], row['root_id'], result['state'], result['problems']))
    return problems


def report(rows, stage, verify=False, checkpoint_dir=None, budget_rows=None, verification=None):
    """The checker's whole answer as a dict; claims_all_100 is true only when a final check passed."""
    problems = check_structure(rows)
    leaf = selected_leaf(rows)
    out = {'stage': stage, 'selected_leaf': leaf, 'problems': problems, 'claims_all_100': False, 'chain_epochs': [],
           'main_checkpoint_sha256': None, 'candidates': None, 'abandoned_checkpoints': [], 'unregistered_files': []}
    if checkpoint_dir:
        out['unregistered_files'] = unregistered_files(rows, checkpoint_dir)
    if leaf is None:
        if stage == 'final':
            problems.append('no leaf has been selected, the main chain is not defined')
        return out
    try:
        chain = main_chain(rows, leaf)
    except LineageError as exc:
        problems.append(str(exc))
        return out
    out['chain_epochs'] = [r['epoch'] for r in chain]
    out['chain_roots'] = [{'epoch': r['epoch'], 'root_id': r['root_id']} for r in chain]
    out['abandoned_checkpoints'] = [{'branch_id': r['branch_id'], 'epoch': r['epoch'], 'root_id': r['root_id']} for r in abandoned(rows, chain)]
    problems.extend(check_running_prefix(chain) if stage == 'running' else check_final(chain))
    if verify:
        problems.extend(verify_files(chain))
    if stage == 'final':
        problems.extend(candidate_problems(chain, budget_rows, verification))
    if stage == 'final' and not problems:
        out['claims_all_100'] = True
        out['main_checkpoint_sha256'] = chain[-1]['checkpoint_sha256']
        out['candidates'] = candidate_list(chain)
    return out


def decide_leaf(path, leaf_sha, basis, reason_code, reason_text='', bindings=None):
    """`path` is the lineage this decision is appended to; `bindings` are the roots the leaf is checked against."""
    row = {'kind': 'leaf_decision', 'leaf_checkpoint_sha256': leaf_sha, 'basis': basis, 'reason_code': reason_code,
           'reason_text': reason_text}
    rows = load_bound_roots(bindings)['rows'] if bindings else load_lines(path)
    trial = rows + [dict(row, _line=len(rows) + 1)]
    problems = check_structure(trial)
    if problems:
        raise LineageError('; '.join(problems))
    append_line(path, row)
    return row


def freeze(path, verify=True, bindings=None, verification=None, budget_rows=None):
    """Freeze the leaf and the candidate list before any formal evaluation (1417 line 19)."""
    if bindings:
        view = load_bound_roots(bindings)
        if view['problems']:
            raise LineageError('; '.join(view['problems']))
        rows, budget_rows = view['rows'], view['budget_rows']
    else:
        rows = load_lines(path)
    result = report(rows, 'final', verify=verify, budget_rows=budget_rows, verification=verification)
    if result['problems']:
        raise LineageError('; '.join(result['problems']))
    row = {'kind': 'candidate_freeze', 'leaf_checkpoint_sha256': result['selected_leaf'],
           'candidate_list_sha256': candidate_sha256(result['candidates']),
           'main_checkpoint_sha256': result['main_checkpoint_sha256']}
    append_line(path, row)
    return row, result['candidates']


def _read_json(path):
    with open(path, encoding='utf-8') as handle:
        return json.load(handle)


def _verification_arg(path):
    if not path:
        return None
    spec = _read_json(path)
    return {'records': entry_verification.load_records(spec['bindings']), 'approved_rule_version': spec['approved_rule_version'],
            'final_root_id': spec['final_root_id']}


def main(argv=None):
    parser = argparse.ArgumentParser(description='RUN_LINEAGE checker')
    sub = parser.add_subparsers(dest='command', required=True)
    check = sub.add_parser('check')
    check.add_argument('--bound-roots', required=True)
    check.add_argument('--stage', required=True, choices=('running', 'final'))
    check.add_argument('--verify-files', action='store_true')
    check.add_argument('--verification')
    decide = sub.add_parser('decide-leaf')
    decide.add_argument('--bound-roots', required=True)
    decide.add_argument('--lineage', required=True)
    decide.add_argument('--leaf-sha', required=True)
    decide.add_argument('--basis', required=True, choices=('initial', 'recovery'))
    decide.add_argument('--reason-code', required=True)
    decide.add_argument('--reason-text', default='')
    freezer = sub.add_parser('freeze')
    freezer.add_argument('--bound-roots', required=True)
    freezer.add_argument('--lineage', required=True)
    freezer.add_argument('--out', required=True)
    freezer.add_argument('--verification')
    args = parser.parse_args(argv)
    try:
        bindings = _read_json(args.bound_roots)
        if args.command == 'check':
            view = load_bound_roots(bindings)
            result = report(view['rows'], args.stage, verify=args.verify_files, budget_rows=view['budget_rows'],
                            verification=_verification_arg(args.verification))
            result['problems'].extend(view['problems'])
            print(json.dumps(result, ensure_ascii=False, indent=1))
            return 1 if result['problems'] else 0
        if args.command == 'decide-leaf':
            print(json.dumps(decide_leaf(args.lineage, args.leaf_sha, args.basis, args.reason_code, args.reason_text, bindings), ensure_ascii=False))
            return 0
        row, candidates = freeze(args.lineage, bindings=bindings, verification=_verification_arg(args.verification))
        with open(args.out, 'x', encoding='utf-8', newline='\n') as handle:
            json.dump(candidates, handle, ensure_ascii=False, indent=1)
        print(json.dumps(row, ensure_ascii=False))
        return 0
    except (LineageError, entry_verification.VerificationRefused) as exc:
        print(json.dumps({'refused': str(exc)}, ensure_ascii=False))
        return 2


if __name__ == '__main__':
    sys.exit(main())
