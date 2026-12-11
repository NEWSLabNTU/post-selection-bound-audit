"""CL602: request the registered controlled stop of a replay at the end of its first epoch (entry_stop.py; train_entry.py:826;
job_formal_local.py:770 -> exit 12, controlled_stopped).  Standard library only; run detached with python3 -I -S.

A request must be one plain JSON file with one link at the run's bound control path, naming exactly this run: its run identity, and the
run_id and branch_id the entry draws at start (entry_stop.py:19-22, 63-123; train_entry.py:674-675).  So this waits until the run's own
lineage file holds its run_start row (train_entry.py:813-816, written after the entry has checked that no request is present,
entry_stop.check_at_start at train_entry.py:671), takes the three values from that row, and places the request: written to a new file in
the control folder, flushed, then renamed onto the control path (one link, whole when it appears).  It is read only at a complete epoch
boundary after that epoch's checkpoint is published (entry_stop.py:137-161), so a request placed during epoch 1 stops the run after
epoch 1.  It never writes anything else in the run's folders, signals nothing, and exits.  If no run_start row appears within the limit,
or the control path already exists, it writes no request and exits with a non-zero code.

usage: python3 -I -S stop_after_epoch1.py LINEAGE CONTROL_PATH RUN_IDENTITY REQUEST_ID LIMIT_S LOG"""
import json
import os
import sys
import time

SCHEMA = 'cl99-stop-request-v1'  # entry_stop.py:19
lineage, control, identity, request_id, limit_s, log_path = sys.argv[1:7]
limit_s = float(limit_s)


def log(text):
    with open(log_path, 'a', encoding='utf-8') as handle:
        handle.write('%s %s\n' % (time.strftime('%Y-%m-%dT%H:%M:%S%z'), text))


def run_start_row():
    try:
        with open(lineage, 'rb') as handle:
            lines = handle.read().split(b'\n')
    except FileNotFoundError:
        return None
    for line in lines:
        if not line.strip():
            continue
        try:
            row = json.loads(line.decode('utf-8'))
        except ValueError:
            continue
        if row.get('kind') == 'run_start' and row.get('root_id') == identity:
            return row
    return None


def main():
    log('start lineage=%s control=%s identity=%s request_id=%s limit_s=%d pid=%d' % (lineage, control, identity, request_id, limit_s, os.getpid()))
    deadline = time.monotonic() + limit_s
    row = None
    while time.monotonic() < deadline:
        row = run_start_row()
        if row is not None:
            break
        time.sleep(15)
    if row is None:
        log('no run_start row within the limit: no request written')
        return 4
    run_id, branch_id = row.get('run_id'), row.get('branch_id')
    if not (isinstance(run_id, str) and len(run_id) == 32 and branch_id == 'b' + run_id[:16]):
        log('run_start row has an unexpected run_id/branch_id: %r %r; no request written' % (run_id, branch_id))
        return 5
    if os.path.lexists(control):
        log('the control path already exists: no request written')
        return 6
    doc = {'schema': SCHEMA, 'run_identity': identity, 'run_id': run_id, 'branch_id': branch_id, 'request_id': request_id}
    data = json.dumps(doc, sort_keys=True).encode('utf-8')
    temp = os.path.join(os.path.dirname(control), '.cl602-stop-request.%d.tmp' % os.getpid())
    fd = os.open(temp, os.O_WRONLY | os.O_CREAT | os.O_EXCL, 0o644)
    try:
        os.write(fd, data)
        os.fsync(fd)
    finally:
        os.close(fd)
    if os.path.lexists(control):
        log('the control path appeared meanwhile: no request placed; the new file stays at %s' % temp)
        return 6
    os.rename(temp, control)
    with open(control, 'rb') as handle:
        back = handle.read()
    st = os.lstat(control)
    log('placed %s bytes=%d nlink=%d same=%s request=%s' % (control, len(back), st.st_nlink, back == data, data.decode('utf-8')))
    return 0 if back == data and st.st_nlink == 1 else 7


if __name__ == '__main__':
    sys.exit(main())
