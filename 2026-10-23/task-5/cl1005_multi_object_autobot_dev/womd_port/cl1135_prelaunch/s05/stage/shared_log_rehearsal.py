"""Start and end line of the one WOMD multi-object opening in the shared access log on the PC (supplement CL1142, P-9; dispatch CL1164, P-1 to P-3).
Order: start -> readback -> release file -> start of the run -> end -> readback.
  shared_log.py start    LOG OWNER_RULING_SHA256 RECORD
  shared_log.py readback LOG RECORD                                          looks only: is the line of RECORD in the log, once, and paired as it must be?
  shared_log.py end      LOG START_LINE_SHA256 RECORD POST_EXIT.json RELEASE.json            after the label process has ended
  shared_log.py end      LOG START_LINE_SHA256 RECORD --not-started NOT_STARTED.json REASON   no label process was started, shown by the server-side report
  shared_log.py end      LOG START_LINE_SHA256 RECORD --unclear REASON                        no evidence: openings and status unknown
RECORD is a new file.  It is written and synced with the line and its digest BEFORE the log is touched: if it cannot be made, the log is not touched.
Exit: 0 written and found once; 3 not written, the log was not touched; 4 the log was touched and the result is not as it must be: look with
readback, do not write again; 5 readback failed.
Writes nothing if the log ends without a line end, or has a broken, repeated or unpaired line of this purpose.
Prints the added line and digests only, nothing of the log's other content."""
import datetime
import hashlib
import json
import os
import re
import sys

# ---- literals
MODE = 'standin'
RUN_ROOT = '/home/thsxw/cl131/cl1005_multiobj/womd/cl1135/s05/reh/formal/root'
CONFIG_SHA256 = '59e2513624d5fc502934e0e7d4ab32670c6da7a518b8dc82ddd172f7ac02a0fc'
# ---- end of literals
PURPOSE = 'CL1005-WOMD-multi-object-single-read'
UNKNOWN = '未知'
H = lambda b: hashlib.sha256(b).hexdigest()  # noqa: E731


def no(t):
    print('NOT WRITTEN: ' + t)
    sys.exit(3)


def now():
    return datetime.datetime.now().astimezone().isoformat(timespec='seconds')


def read(log):
    with open(log, 'rb') as f:
        return f.read()


def lines(b):
    return [x.rstrip(b'\r') for x in b.split(b'\n')]


def state(b):
    """-> ({start digest: [start row, end row or None]}, None), or (None, what is wrong)."""
    if b and not b.endswith(b'\n'):
        return None, 'the last line of the log has no line end'
    pairs = {}
    for x in lines(b):
        if not x.startswith(b'{') or PURPOSE.encode() not in x:
            continue
        try:
            d = json.loads(x.decode('utf-8'))
        except ValueError:
            return None, 'a line of this purpose is broken'
        if not isinstance(d, dict) or d.get('purpose') != PURPOSE:
            continue
        if d.get('kind') == 'start':
            if H(x) in pairs:
                return None, 'a start line of this purpose is there twice'
            pairs[H(x)] = [d, None]
        elif d.get('kind') == 'end':
            k = d.get('start_line_sha256')
            if k not in pairs:
                return None, 'an end line of this purpose has no start line'
            if pairs[k][1] is not None:
                return None, 'a start line of this purpose has two end lines'
            pairs[k][1] = d
        else:
            return None, 'a line of this purpose is neither start nor end'
    return pairs, None


def before(log):
    """The log as it is now, with its pairs; refuses on anything it cannot pair."""
    try:
        b = read(log)
    except OSError as e:
        no('log not readable: %s' % type(e).__name__)
    pairs, wrong = state(b)
    if wrong:
        no(wrong)
    return b, pairs


def put(log, add):
    with open(log, 'ab') as f:
        f.write(add)
        f.flush()
        os.fsync(f.fileno())


def keep(record, d):
    """The record on disk, read back, before the log is touched."""
    try:
        with open(record, 'x', encoding='utf-8', newline='\n') as f:
            f.write(json.dumps(d, indent=1, ensure_ascii=False) + '\n')
            f.flush()
            os.fsync(f.fileno())
        with open(record, encoding='utf-8') as f:
            same = json.load(f) == d
    except (OSError, ValueError) as e:
        no('record not made (%s); the log was not touched' % type(e).__name__)
    if not same:
        no('record not read back; the log was not touched')


def write(log, old, d, record):
    line = json.dumps(d, ensure_ascii=False)
    raw = line.encode('utf-8')
    if raw in lines(old):
        no('this very line is already in the log')
    keep(record, {'kind': d['kind'], 'line_sha256': H(raw), 'line': line, 'log': os.path.abspath(log), 'log_bytes_before': len(old),
                  'log_sha256_before': H(old), 'made_before_the_log_was_touched': now()})
    print('LINE', line)
    print('LINE_SHA256', H(raw))
    try:
        put(log, raw + b'\n')
        new = read(log)
    except OSError as e:
        print('THE LOG MAY HAVE BEEN TOUCHED (%s): look with readback, do not write again' % type(e).__name__)
        sys.exit(4)
    others = [x for x in lines(new[len(old):]) if x and x != raw]
    seen = {'own line in the log': lines(new).count(raw), 'earlier bytes unchanged': new[:len(old)] == old,
            'lines of others added meanwhile': len(others), 'of this purpose among them': sum(PURPOSE.encode() in x for x in others)}
    print('log sha256 before:', H(old), 'after:', H(new))
    print(json.dumps(seen))
    if seen['own line in the log'] != 1 or not seen['earlier bytes unchanged'] or seen['of this purpose among them']:
        print('NOT AS IT MUST BE: report, do not write again')
        sys.exit(4)
    print('WRITTEN')


def start(log, ruling, record):
    if not re.fullmatch('[0-9a-f]{64}', ruling):
        no('digest of the owner ruling')
    old, pairs = before(log)
    for _, e in pairs.values():
        if e is None:
            no('a start line of this purpose has no end line')
        if type(e.get('label_openings')) is not int or e['label_openings'] != 0 or e.get('disagreements'):
            no('the one opening of this purpose is used or not known to be unused')
    write(log, old, {
        'kind': 'start', 'time': now(), 'purpose': PURPOSE, 'mode': MODE,
        'what': 'AutoBot WOMD multi-object supplementary analysis: one scan of the WOMD evaluation labels for seeds 20261006, 20261007, 20261008 together; labels stay in the memory of one process',
        'host': '241', 'run_root': RUN_ROOT, 'scenarios': 5867,
        'deploy_sha256': 'c870ea671892d7ed1a2df2c4b809cb251d54ce3715c436e1d327d080ef3cec73',
        'config_sha256': CONFIG_SHA256,
        'owner_ruling_sha256': ruling, 'openings_allowed': 1}, record)


def readback(log, record):
    def bad(t):
        print('READBACK FAILED:', t)
        sys.exit(5)
    try:
        with open(record, encoding='utf-8') as f:
            r = json.load(f)
        h, kind, raw = r['line_sha256'], r['kind'], r['line'].encode('utf-8')
        b = read(log)
    except (OSError, ValueError, KeyError, TypeError, AttributeError) as e:
        bad('record or log not readable: %s' % type(e).__name__)
    if H(raw) != h:
        bad('the record does not agree with itself')
    n = sum(H(x) == h for x in lines(b))
    if n != 1:
        bad('the line %s is in the log %d times' % (h, n))
    pairs, wrong = state(b)
    if wrong:
        bad('the line %s is in the log once, but %s' % (h, wrong))
    d = json.loads(r['line'])
    if kind == 'start' and pairs.get(h, [0, 0])[1] is not None:
        bad('the start line %s is not open' % h)
    if kind == 'end' and pairs.get(d['start_line_sha256'], [0, 0])[1] != d:
        bad('the end line %s does not close its start line' % h)
    print('READBACK OK', kind, h)


def load(p, what):
    try:
        with open(p, 'rb') as f:
            b = f.read()
        d = json.loads(b.decode('utf-8'))
    except (OSError, ValueError) as e:
        no('%s not readable: %s' % (what, type(e).__name__))
    if not isinstance(d, dict):
        no(what + ' is not an object')
    return d, H(b)


def same_run(run, s, start_sha):
    """The report's run against the open start line."""
    want = {'mode': s.get('mode'), 'run_root': s.get('run_root'), 'shared_log_start_line_sha256': start_sha}
    if want['mode'] != MODE or want['run_root'] != RUN_ROOT or s.get('config_sha256') != CONFIG_SHA256:
        no('the open start line is not one of this script: mode, run root or config')
    for k, v in want.items():
        if not isinstance(run, dict) or run.get(k) != v:
            no('the report is of another run: %s' % k)


def end(log, start_sha, record, what, *rest):
    old, pairs = before(log)
    if pairs.get(start_sha, [0, 0])[1] is not None:
        no('no open start line with this digest')
    s = pairs[start_sha][0]
    d = {'kind': 'end', 'time': now(), 'purpose': PURPOSE, 'start_line_sha256': start_sha}
    files = ('results_main_sha256', 'results_descriptive_sha256', 'server_log_sha256', 'access_record_sha256')
    if what == '--unclear':
        if len(rest) != 1 or not rest[0]:
            no('a reason is needed')
        d.update(exit_code=UNKNOWN, outcome=UNKNOWN, stage=rest[0], label_openings=UNKNOWN, **dict.fromkeys(files, UNKNOWN))
    elif what == '--not-started':
        if len(rest) != 2 or not rest[1]:
            no('the server-side report and a reason are needed')
        p, ps = load(rest[0], 'report')
        same_run(p.get('run'), s, start_sha)
        items = p.get('items')
        if p.get('report') != 'not_started' or type(p.get('label_openings')) is not int or p['label_openings'] != 0 or not isinstance(items, dict) or not items or not all(v is True for v in items.values()):
            no('the report does not show that nothing was started; without proof use --unclear')
        d.update(exit_code='未启动', outcome='not_started', stage=rest[1], label_openings=0, report_sha256=ps, **dict.fromkeys(files))
    else:
        if len(rest) != 1:
            no('the release file is needed')
        p, ps = load(what, 'report')
        rel, rs = load(rest[0], 'release file')
        run = p.get('run')
        same_run(run, s, start_sha)
        if run.get('config_sha256') != s['config_sha256']:
            no('the report is of another run: config_sha256')
        if run.get('release_sha256') != rs:
            no('the report is of another run: release_sha256')
        if (rel.get('run_root'), rel.get('config_sha256'), rel.get('shared_log_start_line_sha256'), rel.get('purpose')) != (s['run_root'], s['config_sha256'], start_sha, PURPOSE):
            no('the release file is not bound to this start line')
        n, proof = p.get('label_openings'), p.get('unused_proof')
        if not (n == UNKNOWN or type(n) is int and n in (0, 1)):
            no('the report gives no number of openings')
        if n == 0 and (p.get('disagreements') or not isinstance(proof, dict) or not proof or not all(v is True for v in proof.values())):
            no('the report says 0 openings without the proof')
        x, fin = p['4_exit'], p['final_record']
        d.update(exit_code=UNKNOWN if x['raw'] is None else x['returncode'] if x['signal'] is None else 'signal %d' % x['signal'], outcome=fin['outcome'] or UNKNOWN,
                 stage='finish' if fin['outcome'] == 'complete' else fin['stage'] or p['2_event_log']['last_stage'] or UNKNOWN, label_openings=n,
                 results_main_sha256=p['results_main_sha256'], results_descriptive_sha256=p['results_descriptive_sha256'],
                 server_log_sha256=p['3_server_log']['sha256'], access_record_sha256=p['1_access_record']['sha256'], release_sha256=rs, report_sha256=ps)
        if p['disagreements']:
            d['disagreements'] = p['disagreements']
    d['rerun'] = 'none; labels are not reopened'
    write(log, old, d, record)


if __name__ == '__main__':
    sys.stdout.reconfigure(encoding='utf-8')
    f = {'start': (start, (3,)), 'readback': (readback, (2,)), 'end': (end, (5, 6))}.get(sys.argv[1] if len(sys.argv) > 1 else '')
    if not f or len(sys.argv) - 2 not in f[1]:
        no('arguments')
    f[0](*sys.argv[2:])
