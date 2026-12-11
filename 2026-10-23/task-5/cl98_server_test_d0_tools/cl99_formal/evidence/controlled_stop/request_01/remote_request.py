"""One authorized CL99 stop request; only a same-directory temp and atomic no-replace publication are writable."""
import base64
import ctypes
import errno
import hashlib
import json
import os
import pwd
import socket
import stat
import time

P = json.loads(base64.b64decode(PAYLOAD_B64))
PHASE = 'precheck'


def emit(section, **facts):
    print(json.dumps(dict(section=section, time_ns=time.time_ns(), **facts), sort_keys=True), flush=True)


def require(ok, record, field):
    if not ok:
        raise ValueError('record=%s field=%s: mismatch or unsafe state' % (record, field))


def components(path):
    require(os.path.normpath(path) == path and path.startswith('/'), path, 'normal_absolute_path')
    current = ''
    for part in path.split('/')[1:]:
        current += '/' + part
        info = os.lstat(current)
        require(not stat.S_ISLNK(info.st_mode), current, 'symlink')
    return info


def read(path, cap=2 << 20):
    info = components(path)
    require(stat.S_ISREG(info.st_mode) and info.st_nlink == 1, path, 'regular_single_link_file')
    require(info.st_size <= cap, path, 'size_cap')
    with open(path, 'rb') as handle:
        data = handle.read(cap + 1)
    require(len(data) <= cap, path, 'read_cap')
    return data


def bound(path, digest):
    data = read(path)
    require(hashlib.sha256(data).hexdigest() == digest, path, 'SHA-256')
    return data


def process(pid, ticks, argv):
    base = '/proc/%d/' % pid
    fields = read(base + 'stat', 65536).decode('ascii').rsplit(')', 1)[1].split()
    require(int(fields[19]) == ticks and fields[0] not in ('Z', 'X', 'x'), base + 'stat', 'start_ticks/state')
    observed = read(base + 'cmdline', 65536).decode('utf-8').split('\0')[:-1]
    require(observed == argv, base + 'cmdline', 'argv')
    uids = [line.split()[1:] for line in read(base + 'status', 65536).decode('ascii').splitlines() if line.startswith('Uid:')]
    require(len(uids) == 1 and len(uids[0]) == 4 and {int(x) for x in uids[0]} == {os.getuid()}, base + 'status', 'Uid')
    return {'pid': pid, 'start_ticks': ticks, 'state': fields[0], 'session': int(fields[3]), 'argv': observed}


def main():
    global PHASE
    require(pwd.getpwuid(os.getuid()).pw_name == P['account'] and os.getuid() == os.geteuid(), 'server', 'account')
    require(socket.gethostname() == P['hostname'], 'server', 'hostname')
    for name, digest in P['source_sha256'].items():
        bound(P['deploy_dir'] + '/' + name, digest)
    module = {'__name__': 'verified_entry_stop', '__file__': P['deploy_dir'] + '/entry_stop.py'}
    exec(compile(bound(module['__file__'], P['source_sha256']['entry_stop.py']), module['__file__'], 'exec'), module)
    config = json.loads(bound(P['config_path'], P['config_sha256']))
    values = {key: spec['value'] for key, spec in config['fields'].items()}
    require(values['run_identity'] == P['identity']['run_identity'], P['config_path'], 'run_identity')
    require(values['output_dir'] == P['output_dir'] and values['run_phase'] == 'formal', P['config_path'], 'output_dir/run_phase')
    require(values['controlled_stop'] == {'control_path': P['control_path']}, P['config_path'], 'controlled_stop')
    require(values['entry_code_sha256'] == P['source_sha256'], P['config_path'], 'entry_code_sha256')
    application = json.loads(bound(values['formal_run_application']['path'], P['machine_application_sha256']))
    require(values['formal_run_application']['sha256'] == P['machine_application_sha256'], P['config_path'], 'formal_application_sha256')
    require([r for r in application['runs'] if r['run_identity'] == P['identity']['run_identity']] == [P['application_run']], 'formal_application', 'target_run')
    record = json.loads(bound(P['run_dir'] + '/run_record.json', P['run_record_sha256']))
    reservation = json.loads(bound(P['output_dir'] + '/reservation.json', P['reservation_sha256']))
    require(record['run_identity'] == P['identity']['run_identity'] and record['config_file_sha256'] == P['config_sha256'], 'run_record', 'run_identity/config_sha256')
    require(record['values']['controlled_stop'] == values['controlled_stop'], 'run_record', 'controlled_stop')
    require(reservation['run_identity'] == P['identity']['run_identity'] and reservation['run_id'] == P['identity']['run_id'], 'reservation', 'run_identity/run_id')
    starts = [json.loads(line) for line in read(P['output_dir'] + '/RUN_LINEAGE.jsonl').splitlines() if line.strip()]
    starts = [row for row in starts if row.get('kind') == 'run_start']
    require(len(starts) == 1, 'RUN_LINEAGE', 'single_run_start')
    start = starts[0]
    require(all(start[k] == P['identity'][q] for k, q in [('root_id', 'run_identity'), ('run_id', 'run_id'), ('branch_id', 'branch_id')]), 'RUN_LINEAGE', 'target_identity')
    require(start['binding_config_sha256'] == record['binding_config_sha256'], 'RUN_LINEAGE', 'binding_config_sha256')
    parent, final = os.path.split(P['control_path'])
    info = components(parent)
    require(stat.S_ISDIR(info.st_mode) and info.st_uid == os.getuid() and info.st_mode & 0o022 == 0, parent, 'owned_directory_permissions')
    dirfd = os.open(parent, os.O_RDONLY | os.O_DIRECTORY | os.O_NOFOLLOW)
    try:
        opened = os.fstat(dirfd)
        require((opened.st_dev, opened.st_ino) == (info.st_dev, info.st_ino), parent, 'directory_identity')
        state, facts = module['read_request'](P['control_path'])
        if state != 'absent':
            require(state == 'read' and not module['judge'](facts.get('document'), P['identity']), P['control_path'], 'existing_request')
            emit('request_verified', action='existing_valid', control_path=P['control_path'], facts=facts, identity=P['identity'])
            emit('done', action='existing_valid', request_sha256=facts['content_sha256'])
            return
        for path in (P['run_dir'] + '/run_end_record.json', P['deploy_dir'] + '/job/terminal.json'):
            if os.path.lexists(path):
                emit('done', action='already_ended_no_write', path=path, record=json.loads(read(path)))
                return
        require(read('/proc/sys/kernel/random/boot_id', 65536).decode('ascii').strip() == reservation['worker_boot_id'], 'reservation', 'worker_boot_id')
        require(os.readlink('/proc/%d/ns/pid' % reservation['worker_pid']) == reservation['worker_pid_namespace'], 'reservation', 'worker_pid_namespace')
        require(reservation['worker_pid'] == P['worker_pid'] and reservation['worker_start_ticks'] == P['worker_start_ticks'], 'reservation', 'worker_pid/start_ticks')
        job = json.loads(bound(P['deploy_dir'] + '/job/job_started.json', P['job_started_sha256']))
        job_live = process(job['pid'], job['start_ticks'], job['argv_seen'])
        worker_live = process(reservation['worker_pid'], reservation['worker_start_ticks'], record['startup']['orig_argv'])
        emit('precheck', identity=P['identity'], control_path=P['control_path'], job=job_live, worker=worker_live, source_files_verified=len(P['source_sha256']))
        libc = ctypes.CDLL(None, use_errno=True)
        publish = libc.renameat2
        publish.argtypes = [ctypes.c_int, ctypes.c_char_p, ctypes.c_int, ctypes.c_char_p, ctypes.c_uint]
        publish.restype = ctypes.c_int
        require(not module['judge'](P['request'], P['identity']), 'new_request', 'interface')
        data = (json.dumps(P['request'], sort_keys=True, separators=(',', ':')) + '\n').encode('utf-8')
        require(len(data) <= module['MAX_BYTES'], 'new_request', 'MAX_BYTES')
        temporary = '.' + final + '.' + P['request']['request_id'] + '.tmp'
        PHASE = 'writing_temporary'
        fd = os.open(temporary, os.O_WRONLY | os.O_CREAT | os.O_EXCL | os.O_NOFOLLOW, 0o600, dir_fd=dirfd)
        try:
            done = 0
            while done < len(data):
                count = os.write(fd, data[done:])
                require(count > 0, temporary, 'write_progress')
                done += count
            os.fsync(fd)
        finally:
            os.close(fd)
        require(bound(parent + '/' + temporary, hashlib.sha256(data).hexdigest()) == data, temporary, 'complete_fsynced_content')
        PHASE = 'publishing'
        result = publish(dirfd, os.fsencode(temporary), dirfd, os.fsencode(final), 1)
        if result != 0:
            error = ctypes.get_errno()
            if error != errno.EEXIST:
                raise OSError(error, 'renameat2(RENAME_NOREPLACE): %s' % P['control_path'])
            state, facts = module['read_request'](P['control_path'])
            require(state == 'read' and not module['judge'](facts.get('document'), P['identity']), P['control_path'], 'raced_existing_request')
            emit('done', action='raced_existing_valid', facts=facts, retained_temporary=parent + '/' + temporary)
            return
        PHASE = 'published_readback'
        os.fsync(dirfd)
        state, facts = module['read_request'](P['control_path'])
        require(state == 'read' and facts['document'] == P['request'] and not module['judge'](facts['document'], P['identity']), P['control_path'], 'published_request_identity')
        require(facts['content_sha256'] == hashlib.sha256(data).hexdigest(), P['control_path'], 'published_request_SHA-256')
        emit('request_verified', action='created', control_path=P['control_path'], publication='renameat2(RENAME_NOREPLACE)', file_fsync=True, directory_fsync=True, facts=facts)
        emit('done', action='created', request_sha256=facts['content_sha256'], request_id=P['request']['request_id'])
    finally:
        os.close(dirfd)


if __name__ == '__main__':
    try:
        main()
    except Exception as exc:
        emit('failed', phase=PHASE, error=repr(exc), no_retry=True, no_cleanup=True)
        raise
