"""Read-only CL99 stop verification. Only the ledger status RPC is sent; no server files are written."""
import base64
import hashlib
import json
import os
import socket
import stat
import subprocess
import time

P = json.loads(base64.b64decode(PAYLOAD_B64))


def require(ok, record, field):
    if not ok:
        raise ValueError('record=%s field=%s: mismatch' % (record, field))


def checked(path):
    current = ''
    for part in path.split('/')[1:]:
        current += '/' + part
        info = os.lstat(current)
        require(not stat.S_ISLNK(info.st_mode), current, 'symlink')
    return info


def read(path, cap=2 << 20, tail=False):
    info = checked(path)
    require(stat.S_ISREG(info.st_mode) and info.st_nlink == 1, path, 'regular_single_link_file')
    require(tail or info.st_size <= cap, path, 'size_cap')
    with open(path, 'rb') as handle:
        if tail and info.st_size > cap:
            handle.seek(info.st_size - cap)
        data = handle.read(cap + 1)
    require(len(data) <= cap, path, 'read_cap')
    return data


def optional(path):
    try:
        data = read(path)
    except FileNotFoundError:
        return None
    return json.loads(data)


def lines(path):
    data = read(path)
    return [json.loads(line) for line in data.splitlines() if line.strip()], hashlib.sha256(data).hexdigest()


def last_step():
    data = read(P['run_dir'] + '/step_log_rank0.jsonl', 65536, tail=True)
    rows = data.splitlines()
    if not data.endswith(b'\n'):
        rows = rows[:-1]
    require(bool(rows), 'step_log', 'complete_last_row')
    return json.loads(rows[-1])


def alive(pid, ticks):
    try:
        fields = read('/proc/%d/stat' % pid, 65536).decode('ascii').rsplit(')', 1)[1].split()
    except FileNotFoundError:
        return {'pid': pid, 'running': False, 'state': 'absent'}
    same = int(fields[19]) == ticks
    return {'pid': pid, 'running': same and fields[0] not in ('Z', 'X', 'x'), 'same_start': same, 'state': fields[0], 'start_ticks': int(fields[19])}


def ledger_status():
    require(stat.S_ISSOCK(checked(P['ledger_socket']).st_mode), 'ledger', 'socket')
    with socket.socket(socket.AF_UNIX, socket.SOCK_STREAM) as sock:
        sock.settimeout(30)
        try:
            sock.connect(P['ledger_socket'])
        except OSError as exc:
            return {'reachable': False, 'error': str(exc)}
        sock.sendall(b'{"op":"status"}\n')
        with sock.makefile('rb') as handle:
            response = json.loads(handle.readline(64 << 20))
    require(response.get('ok') is True, 'ledger', 'status_response')
    result = response['result']
    rows = [r for r in result.get('reservations', []) if r.get('task_id') == P['ledger_task_id']]
    require(len(rows) == 1 and rows[0]['token'] == P['ledger_token'] and rows[0]['output_root'] == P['output_dir'], 'ledger', 'target_reservation')
    return {'reservation': rows[0], 'stage': result['stages']['autobot_training']}


def main():
    require(socket.gethostname() == P['hostname'], 'server', 'hostname')
    config_bytes = read(P['config_path'])
    require(hashlib.sha256(config_bytes).hexdigest() == P['config_sha256'], 'config', 'SHA-256')
    config = json.loads(config_bytes)
    values = {k: v['value'] for k, v in config['fields'].items()}
    require(values['run_identity'] == P['identity']['run_identity'] and values['controlled_stop'] == {'control_path': P['control_path']}, 'config', 'run_identity/control_path')
    request_bytes = read(P['control_path'], 4096)
    require(hashlib.sha256(request_bytes).hexdigest() == P['request_sha256'] and json.loads(request_bytes) == P['request'], 'request', 'SHA-256/document')
    require(hashlib.sha256(read(P['deploy_dir'] + '/entry_stop.py')).hexdigest() == P['source_sha256']['entry_stop.py'], 'entry_stop.py', 'SHA-256')
    lineage, lineage_sha = lines(P['output_dir'] + '/RUN_LINEAGE.jsonl')
    start = [r for r in lineage if r.get('kind') == 'run_start']
    require(len(start) == 1 and start[0]['run_id'] == P['identity']['run_id'] and start[0]['branch_id'] == P['identity']['branch_id'] and start[0]['root_id'] == P['identity']['run_identity'], 'RUN_LINEAGE', 'run_start_identity')
    events, _ = lines(P['run_dir'] + '/run_events.jsonl')
    accepted = [r for r in events if r.get('kind') == 'controlled_stop_accepted']
    invalid = [r for r in events if r.get('kind') == 'controlled_stop_seen' and r.get('content_sha256') == P['request_sha256'] and r.get('effective') is False]
    step = last_step()
    checkpoints = [r for r in lineage if r.get('kind') == 'checkpoint_complete']
    end = optional(P['run_dir'] + '/run_end_record.json')
    terminal = optional(P['deploy_dir'] + '/job/terminal.json')
    worker = alive(P['worker_pid'], P['worker_start_ticks'])
    job = alive(P['job_pid'], P['job_start_ticks'])
    out = {'section': 'stop_check', 'time_ns': time.time_ns(), 'identity': P['identity'], 'request_sha256': P['request_sha256'], 'request_id': P['request']['request_id'], 'worker': worker, 'job': job, 'latest_step': step, 'checkpoint_epochs': [r['epoch'] for r in checkpoints], 'accepted_events': accepted, 'invalid_request_events': invalid, 'run_end': end, 'job_terminal': terminal, 'state': 'pending_epoch_boundary'}
    if end is not None:
        out.update(completed_epochs=end.get('completed_epochs'), terminal_state=end.get('terminal_state'),
                   last_complete_checkpoint=end.get('last_complete_checkpoint'))
    if invalid or (accepted and step['epoch'] > accepted[-1]['epoch']) or (P.get('baseline_epoch') is not None and step['epoch'] > P['baseline_epoch'] and not accepted):
        out['state'] = 'request_not_effective'
    elif end is not None:
        if end.get('terminal_state') != 'controlled_stopped':
            out['state'] = 'unexpected_run_end'
        else:
            n = end['completed_epochs']
            require(all(end[k] == P['identity'][k] for k in ('run_identity', 'run_id', 'branch_id')), 'run_end', 'identity')
            require(0 < n < 100 and end['saved_epochs'] == list(range(1, n + 1)), 'run_end', 'complete_epoch_prefix')
            require(len(accepted) == 1 and accepted[0]['epoch'] == n and accepted[0]['request_id'] == P['request']['request_id'] and accepted[0]['content_sha256'] == P['request_sha256'] and accepted[0]['effective'] is True, 'events', 'accepted_request')
            require(end['controlled_stop']['request_id'] == P['request']['request_id'] and end['controlled_stop']['epoch'] == n, 'run_end', 'controlled_stop')
            require([r['epoch'] for r in checkpoints] == list(range(1, n + 1)), 'RUN_LINEAGE', 'complete_epoch_prefix')
            checkpoint = checkpoints[-1]
            expected = P['output_dir'] + '/checkpoints/epoch=%03d-%s.ckpt' % (n, P['identity']['branch_id'])
            require(checkpoint['checkpoint_path'] == expected and checkpoint['publication']['sha_readback'] is True and checkpoint['global_step'] == n * 5515, 'checkpoint', 'path/SHA_readback/global_step')
            require(end['last_complete_checkpoint']['checkpoint_sha256'] == checkpoint['checkpoint_sha256'] and end['last_complete_checkpoint']['epoch'] == n, 'run_end', 'last_checkpoint')
            budget, _ = lines(P['run_dir'] + '/budget_log.jsonl')
            for epoch_row in checkpoints:
                e = epoch_row['epoch']
                for event in ('after_save', 'post_complete'):
                    matches = [r for r in budget if r.get('epoch') == e and r.get('event') == event]
                    require(len(matches) == 1 and matches[0]['passed'] is True and matches[0]['checkpoint_sha256'] == epoch_row['checkpoint_sha256'], 'budget epoch=%d' % e, event)
                if e > 1:
                    require(epoch_row['prev_same_branch']['checkpoint_sha256'] == checkpoints[e - 2]['checkpoint_sha256'], 'RUN_LINEAGE', 'previous_checkpoint_SHA')
            require(step['epoch'] == n and step['batch_idx'] == 5514 and step['global_step'] == n * 5515 and step['indices_count'] == 40, 'step_log', 'stopped_at_complete_epoch')
            info = checked(expected)
            require(stat.S_ISREG(info.st_mode) and info.st_nlink == 1 and info.st_size <= 128 << 20, expected, 'checkpoint_file')
            digest = hashlib.sha256()
            with open(expected, 'rb') as handle:
                for block in iter(lambda: handle.read(1 << 20), b''):
                    digest.update(block)
            require(digest.hexdigest() == checkpoint['checkpoint_sha256'], expected, 'actual_SHA-256')
            ledger = ledger_status()
            out.update(last_checkpoint=checkpoint, checkpoint_actual_sha256=digest.hexdigest(), checkpoint_actual_bytes=info.st_size, lineage_sha256=lineage_sha, budget_checks_passed=True, ledger=ledger)
            out['last_complete_checkpoint'] = {'filename': os.path.basename(expected), 'bytes': info.st_size,
                                               'sha256': digest.hexdigest()}
            out['state'] = 'stopping_postcheck'
            if ledger.get('reachable') is False:
                out['state'] = 'stopping_postcheck_ledger_unreachable'
            elif not worker['running'] and ledger['reservation']['state'] == 'COMMITTED' and terminal is not None:
                require(terminal.get('state') == 'completed_controlled_stopped' and terminal['result']['completed_epochs'] == n, 'job_terminal', 'controlled_stop_result')
                out['state'] = 'confirmed_controlled_stopped'
    elif terminal is not None or not worker['running']:
        out['state'] = 'worker_ended_without_controlled_stop_record'
    out['uptime_s'] = subprocess.check_output(['uptime', '-s'], encoding='utf-8', timeout=15).strip()
    out['nvidia_smi'] = subprocess.check_output(['nvidia-smi'], encoding='utf-8', timeout=30).strip()
    print(json.dumps(out, sort_keys=True), flush=True)


if __name__ == '__main__':
    main()
