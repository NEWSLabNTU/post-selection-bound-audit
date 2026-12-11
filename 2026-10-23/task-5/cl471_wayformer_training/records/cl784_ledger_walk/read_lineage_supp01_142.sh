#!/usr/bin/env bash
set -eu
nvidia-smi -L >/dev/null
date -Iseconds
exec /usr/bin/python3 -I -S -B - <<'CL784_PY'
from datetime import datetime
import json
import os
from pathlib import Path, PurePosixPath
import re

root = Path('/tmp3/thsxw_wf/train')
state_file = Path('/tmp3/thsxw_wf/formal_v3_2/daemon_state.json')
seeds = (20261006, 20261007, 20261008)

def emit(kind, record):
    print(kind, json.dumps(record, ensure_ascii=True, sort_keys=True), flush=True)

def read_record(path):
    if path.suffix not in ('.json', '.jsonl') or path.resolve() != path:
        raise ValueError(f'not a direct allowed text record: {path}')
    if path != state_file and not path.is_relative_to(root):
        raise ValueError(f'path escaped record root: {path}')
    with path.open('rb') as handle:
        before = os.fstat(handle.fileno())
        raw = handle.read(before.st_size)
        after = os.fstat(handle.fileno())
    stable = before.st_size == after.st_size and before.st_mtime_ns == after.st_mtime_ns
    if len(raw) != before.st_size:
        raise ValueError(f'record shortened during read: {path}')
    return raw, before, stable

def parse_lines(raw):
    lines = raw.splitlines()
    if raw and not raw.endswith(b'\n'):
        lines = lines[:-1]
    return [(n, json.loads(line)) for n, line in enumerate(lines, 1) if line.strip()]

def short_state(entry):
    return {key: entry[key] for key in ('state', 'started', 'ended', 'result', 'version') if key in entry}

state = json.loads(read_record(state_file)[0])
for seed in seeds:
    choices = [(entry['version'], rid, entry) for rid, entry in state['runs'].items()
               if entry['seed'] == seed and re.fullmatch(fr'formal-s{seed}-v[1-9]\d*', rid)]
    version, rid, entry = max(choices, key=lambda x: x[0])
    if rid != f'formal-s{seed}-v{version}':
        raise ValueError(f'run version and root identity disagree: {rid}')
    emit('DAEMON', dict(file=str(state_file), seed=seed, run=rid, **short_state(entry)))

    lineage = root / rid / 'RUN_LINEAGE.jsonl'
    raw, st, stable = read_record(lineage)
    rows = parse_lines(raw)
    completed = [(n, r) for n, r in rows if r['kind'] == 'checkpoint_complete' and r['root_id'] == rid]
    if not completed:
        raise ValueError(f'no checkpoint completion row: {rid}')
    line_no, row = max(completed, key=lambda x: x[1]['epoch'])
    epoch = row['epoch']
    digest = row['checkpoint_sha256']
    run_id = row['run_id']
    if not re.fullmatch(r'[a-f0-9]{32}', run_id) or not re.fullmatch(r'[a-f0-9]{64}', digest):
        raise ValueError(f'invalid recorded identity: {rid}')
    if len([r for _, r in completed if r['epoch'] == epoch]) != 1:
        raise ValueError(f'nonunique latest epoch: {rid}')
    recorded_name = PurePosixPath(row['checkpoint_path'])
    expected_name = PurePosixPath(str(root / rid / 'checkpoints' / f'epoch={epoch:03d}-b{run_id[:16]}.ckpt'))
    if recorded_name != expected_name or row['branch_id'] != f'b{run_id[:16]}':
        raise ValueError(f'recorded checkpoint path or branch disagrees: {rid}')

    budget_path = root / rid / 'runs' / run_id / 'budget_log.jsonl'
    budget_rows = parse_lines(read_record(budget_path)[0])
    events = {}
    for name in ('after_save', 'post_complete'):
        matches = [(n, r) for n, r in budget_rows if r['event'] == name
                   and r.get('checkpoint_sha256') == digest and r.get('epoch') == epoch]
        events[name] = [dict(line=n, passed=r.get('passed')) for n, r in matches]

    if row['publication']['sha_readback'] is not True or any(
            len(matches) != 1 or matches[0]['passed'] is not True for matches in events.values()):
        raise ValueError(f'latest checkpoint completion row has incomplete publication records: {rid}')

    time_keys = ('timestamp', 'time', 'at', 'created_at', 'completed_at', 'published_at', 'ts')
    row_time = {key: row[key] for key in time_keys if key in row}
    tail_is_checkpoint = raw.endswith(b'\n') and line_no == rows[-1][0]
    lineage_mtime = datetime.fromtimestamp(st.st_mtime).astimezone().isoformat(timespec='microseconds')
    emit('CHECKPOINT', dict(seed=seed, run=rid, epoch=epoch, checkpoint_path=str(recorded_name),
                            recorded_sha256=digest, lineage_file=str(lineage), lineage_line=line_no,
                            lineage_last_nonempty_line=rows[-1][0], lineage_read_stable=stable,
                            lineage_tail_is_checkpoint=tail_is_checkpoint,
                            lineage_mtime= lineage_mtime, lineage_mtime_ns=st.st_mtime_ns,
                            row_time_fields=row_time, budget_file=str(budget_path), budget_checks=events))

    if seed in (20261006, 20261007):
        result = entry['result']
        terminal = root / rid / 'runs' / run_id / 'run_end_record.json'
        final = json.loads(read_record(terminal)[0])
        last = final['last_complete_checkpoint']
        consistent = (entry['state'] == result['status'] == final['terminal_state'] == 'finished'
                      and result['exit_code'] == 0
                      and result['completed_epochs'] == final['completed_epochs'] == last['epoch'] == epoch == 150
                      and last['checkpoint_path'] == str(recorded_name)
                      and last['checkpoint_sha256'] == digest)
        if not consistent:
            raise ValueError(f'terminal records disagree: {rid}')
        emit('TERMINAL_MATCH', dict(seed=seed, file=str(terminal), terminal_state=final['terminal_state'],
                                    completed_epochs=final['completed_epochs'], last_complete_checkpoint=last))
CL784_PY
