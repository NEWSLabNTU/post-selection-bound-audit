"""Start and end line of the one WOMD multi-object opening in the shared access log on the PC (supplement CL1142, P-9).
Order: start -> readback -> release file -> start of the run -> end.
  shared_log.py start    LOG OWNER_RULING_SHA256 RECORD [HEADING]   appends, syncs; RECORD (new file) keeps the line's digest
  shared_log.py readback LOG RECORD                                 reads raw bytes back, strips the line end, compares
  shared_log.py end      LOG START_LINE_SHA256 POST_EXIT.json [HEADING]      after the label process has ended
  shared_log.py end      LOG START_LINE_SHA256 --not-started REASON [HEADING]   gate refused or no label process
  shared_log.py end      LOG START_LINE_SHA256 --unclear REASON [HEADING]       no evidence: openings and status unknown
Writes nothing if the log ends without a line end, or has a broken, repeated or unpaired line of this purpose.
Lines pair by the start line's digest.  Prints the added line and digests only, nothing of the log's other content."""
import datetime
import hashlib
import json
import os
import re
import sys

PURPOSE = 'CL1005-WOMD-multi-object-single-read'
UNKNOWN = '未知'
H = lambda b: hashlib.sha256(b).hexdigest()  # noqa: E731


def no(t):
    print('NOT WRITTEN: ' + t)
    sys.exit(3)


def read(log):
    if not os.path.isfile(log):
        no('log absent')
    with open(log, 'rb') as f:
        return f.read()


def state(b):
    """-> {start digest: end row or None}; refuses on anything it cannot pair."""
    if b and not b.endswith(b'\n'):
        no('the last line of the log has no line end')
    pairs = {}
    for raw in b.split(b'\n'):
        x = raw.rstrip(b'\r')
        if not x.startswith(b'{') or PURPOSE.encode() not in x:
            continue
        try:
            d = json.loads(x.decode('utf-8'))
        except ValueError:
            no('a line of this purpose is broken')
        if d.get('purpose') != PURPOSE:
            continue
        if d.get('kind') == 'start':
            if H(x) in pairs:
                no('a start line of this purpose is there twice')
            pairs[H(x)] = None
        elif d.get('kind') == 'end':
            k = d.get('start_line_sha256')
            if k not in pairs:
                no('an end line of this purpose has no start line')
            if pairs[k] is not None:
                no('a start line of this purpose has two end lines')
            pairs[k] = d
        else:
            no('a line of this purpose is neither start nor end')
    return pairs


def append(log, old, d, heading):
    if '\n' in heading or '\r' in heading or PURPOSE in heading:
        no('heading')
    line = json.dumps(d, ensure_ascii=False)
    add = ((heading + '\n') if heading else '').encode('utf-8') + (line + '\n').encode('utf-8')
    with open(log, 'ab') as f:
        f.write(add)
        f.flush()
        os.fsync(f.fileno())
    new = read(log)
    print('old log sha256:', H(old), 'new log sha256:', H(new))
    print('only this was added:', new == old + add)
    print('LINE', line)
    print('LINE_SHA256', H(line.encode('utf-8')))
    if new != old + add:
        sys.exit(4)
    return H(line.encode('utf-8'))


def now():
    return datetime.datetime.now().astimezone().isoformat(timespec='seconds')


def start(log, ruling, record, heading=''):
    if not re.fullmatch('[0-9a-f]{64}', ruling):
        no('digest of the owner ruling')
    if os.path.lexists(record):
        no('record file exists')
    old = read(log)
    for e in state(old).values():
        if e is None:
            no('a start line of this purpose has no end line')
        if e.get('label_openings') != 0:
            no('the one opening of this purpose is used or not known to be unused')
    h = append(log, old, {
        'kind': 'start', 'time': now(), 'purpose': PURPOSE,
        'what': 'AutoBot WOMD multi-object supplementary analysis: one scan of the WOMD evaluation labels for seeds 20261006, 20261007, 20261008 together; labels stay in the memory of one process',
        'host': '241', 'run_root': '/home/thsxw/cl131/cl1005_multiobj/womd/formal/root', 'scenarios': 5867,
        'deploy_sha256': 'c870ea671892d7ed1a2df2c4b809cb251d54ce3715c436e1d327d080ef3cec73',
        'config_sha256': '071916e9845e64e12cfd5260c0aa7dbb59327be76984c60e44f762fc74873d77',
        'owner_ruling_sha256': ruling, 'openings_allowed': 1}, heading)
    with open(record, 'x', newline='\n') as f:
        f.write(h + '\n')


def readback(log, record):
    with open(record) as f:
        h = f.read().strip()
    b = read(log)
    found = [x for x in b.split(b'\n') if H(x) == h]
    if len(found) != 1 or state(b).get(h, 0) is not None:
        print('READBACK FAILED: the log does not hold one open start line with digest', h)
        sys.exit(5)
    print('READBACK OK', h)


def end(log, start_sha, what, *rest):
    d = {'kind': 'end', 'time': now(), 'purpose': PURPOSE, 'start_line_sha256': start_sha}
    nothing = {'results_main_sha256': None, 'results_descriptive_sha256': None, 'server_log_sha256': None, 'access_record_sha256': None}
    if what in ('--not-started', '--unclear'):
        if not rest or not rest[0]:
            no('a reason is needed')
        reason, heading = rest[0], rest[1] if len(rest) > 1 else ''
        if what == '--not-started':
            d.update(exit_code='未启动', outcome='not_started', stage=reason, label_openings=0, **nothing)
        else:
            d.update(exit_code=UNKNOWN, outcome=UNKNOWN, stage=reason, label_openings=UNKNOWN, **dict.fromkeys(nothing, UNKNOWN))
    else:
        heading = rest[0] if rest else ''
        with open(what, encoding='utf-8') as f:
            p = json.load(f)
        x, fin = p['4_exit'], p['final_record']
        d.update(exit_code=x['returncode'] if x['signal'] is None else 'signal %d' % x['signal'], outcome=fin['outcome'] or UNKNOWN,
                 stage='finish' if fin['outcome'] == 'complete' else fin['stage'] or p['2_event_log']['last_stage'] or UNKNOWN, label_openings=p['label_openings'],
                 results_main_sha256=p['results_main_sha256'], results_descriptive_sha256=p['results_descriptive_sha256'],
                 server_log_sha256=p['3_server_log']['sha256'], access_record_sha256=p['1_access_record']['sha256'])
        if p['disagreements']:
            d['disagreements'] = p['disagreements']
    d['rerun'] = 'none; labels are not reopened'
    old = read(log)
    if state(old).get(start_sha, 0) is not None:
        no('no open start line with this digest')
    append(log, old, d, heading)


if __name__ == '__main__':
    sys.stdout.reconfigure(encoding='utf-8')
    f = {'start': (start, (3, 4)), 'readback': (readback, (2,)), 'end': (end, (3, 4, 5))}.get(sys.argv[1] if len(sys.argv) > 1 else '')
    if not f or len(sys.argv) - 2 not in f[1]:
        no('arguments')
    f[0](*sys.argv[2:])
