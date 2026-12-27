"""P-1 to P-3 on made-up logs (the real shared log is not opened).  usage: test_shared_log_s05.py cases | rehearse | close FETCHED
cases: formal script, made-up logs and made-up reports.  rehearse: start line of the 241 rehearsal, read back; its digest goes to stage/REH_LINE_SHA.txt.
close: end lines from the reports fetched from 241."""
import contextlib
import hashlib
import importlib.util
import io
import json
import os
import re
import subprocess
import sys

D = 'records/log_s05'
os.makedirs(D, exist_ok=True)
P = lambda n: os.path.join(D, n)  # noqa: E731
sha = lambda b: hashlib.sha256(b).hexdigest()  # noqa: E731
rd = lambda n: open(P(n), 'rb').read()  # noqa: E731
OLD = '# made-up access log\n\n## 第 1 条\n\n{"kind": "start", "purpose": "something else"}\n{"kind": "broken, of another purpose"\n文字\n'.encode('utf-8')
OTHER = '{"kind": "start", "purpose": "another task", "time": "now"}\n'.encode('utf-8')
R = sha(open('stage/NOT_A_RULING.txt', 'rb').read())
FORMAL, REH = 'stage/shared_log.py', 'stage/shared_log_rehearsal.py'
U = '未知'
bad = n = 0


def w(name, b):
    with open(P(name), 'xb') as f:
        f.write(b if isinstance(b, bytes) else json.dumps(b, ensure_ascii=False).encode('utf-8'))
    return P(name)


def note(name, want, got, more=''):
    global bad, n
    ok = want == got
    bad, n = bad + (not ok), n + 1
    print('%s | expected %s | observed %s | %s%s' % (name, want, got, 'OK' if ok else 'DIFFERENT', more))


def out(r_code, text, name, rc, want):
    note(name, 'rc %d, text %r' % (rc, want), 'rc %s, text %r' % (r_code, want if want in text else text[-400:]), '\n   ' + text.strip().replace('\n', '\n   '))
    return text


def run(name, script, *a, rc=0, want=''):
    r = subprocess.run([sys.executable, '-B', script, *a], capture_output=True, encoding='utf-8')
    return out(r.returncode, r.stdout + r.stderr, name, rc, want)


def inside(name, script, change, *a, rc=0, want=''):
    """The same script in this process, with one of its functions changed: what happens in the window of the write."""
    spec = importlib.util.spec_from_file_location('m', script)
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    change(m)
    b, code = io.StringIO(), 0
    with contextlib.redirect_stdout(b):
        try:
            getattr(m, a[0])(*a[1:])
        except SystemExit as e:
            code = e.code
    return out(code, b.getvalue(), name, rc, want)


def line_of(rec):
    j = json.loads(rd(rec))
    return j['line'].encode('utf-8'), j['line_sha256']


def times(log, rec):
    raw, h = line_of(rec)
    return rd(log).split(b'\n').count(raw), sha(raw) == h


def report(root, mode, cfg, rel_sha, start_sha, **kv):
    d = {'run': {'mode': mode, 'run_root': root, 'config_sha256': cfg, 'release_sha256': rel_sha, 'shared_log_start_line_sha256': start_sha, 'pid': '1'},
         '1_access_record': {'sha256': 'd' * 64}, '2_event_log': {'last_stage': 'main'}, '3_server_log': {'sha256': 'c' * 64}, '4_exit': {'returncode': None, 'signal': 9, 'raw': 137},
         'final_record': {'name': None, 'sha256': None, 'outcome': None, 'stage': None}, 'results_main_sha256': None, 'results_descriptive_sha256': None, 'label_openings': 1, 'unused_proof': {'x': False}, 'disagreements': ['no single whole final record']}
    d.update(kv)
    return d


def release(root, cfg, start_sha):
    return {'purpose': 'CL1005-WOMD-multi-object-single-read', 'mode': 'real', 'run_root': root, 'config_sha256': cfg, 'registered_release': ['x', 'y'], 'owner_ruling': ['x', 'y'], 'shared_log_start_line_sha256': start_sha}


def keys(name, rec, which, extra):
    """Fields against the draft of delivery section 7; the fields added since are named here."""
    d = open('../../DELIVERY_CL1020_29_WOMD_MULTI_OBJECT_20261212.md', encoding='utf-8').read()
    dr = re.findall(r'```text\n(\{"kind": .*?\})\n```', d, re.S)[which]
    note(name + ': fields of the draft and ' + ', '.join(extra), sorted(set(re.findall(r'"([a-z0-9_]+)": ', dr)) | set(extra)), sorted(json.loads(line_of(rec)[0])))


lit = dict(re.findall(r"^(MODE|RUN_ROOT|CONFIG_SHA256) = '([^']+)'$", open(FORMAL, encoding='utf-8').read(), re.M))
ROOT, CFG = lit['RUN_ROOT'], lit['CONFIG_SHA256']

if sys.argv[1] == 'rehearse':
    w('REH_LOG.md', OLD)
    run('start', REH, 'start', P('REH_LOG.md'), R, P('REH_START.json'), want='\nWRITTEN')
    run('read back', REH, 'readback', P('REH_LOG.md'), P('REH_START.json'), want='READBACK OK start')
    with open('stage/REH_LINE_SHA.txt', 'x', newline='\n') as f:
        f.write(line_of('REH_START.json')[1] + '\n')

elif sys.argv[1] == 'close':
    G = sys.argv[2]
    s = line_of('REH_START.json')[1]
    before = rd('REH_LOG.md')
    rel = os.path.join(G, 'RELEASE.json')
    # P-3, the dispatch's own case: a formal start line, and the report of the rehearsal
    w('F.md', OLD)
    run('P-3 formal start line', FORMAL, 'start', P('F.md'), R, P('F.json'), want='\nWRITTEN')
    f, b = line_of('F.json')[1], rd('F.md')
    run('P-3 must fail: report of the rehearsal for the formal start line', FORMAL, 'end', P('F.md'), f, P('F_end.json'), os.path.join(G, 'ev/POST_EXIT.json'), rel, rc=3, want='the report is of another run: mode')
    run('P-3 must fail: "not started" report of the rehearsal for the formal start line', FORMAL, 'end', P('F.md'), f, P('F_end.json'), '--not-started', os.path.join(G, 'NOT_STARTED_reh.json'), 'x', rc=3, want='the report is of another run: mode')
    note('log and record after the two refusals', (b, False), (rd('F.md'), os.path.exists(P('F_end.json'))))
    # refused reports of the rehearsal itself
    run('report of another run with the same start line (stopped early)', REH, 'end', P('REH_LOG.md'), s, P('REH_x.json'), os.path.join(G, 't_stop/POST_EXIT.json'), rel, rc=3, want='the report is of another run: run_root')
    run('"not started", taken after the run', REH, 'end', P('REH_LOG.md'), s, P('REH_x.json'), '--not-started', os.path.join(G, 'NOT_STARTED_after.json'), 'x', rc=3, want='does not show that nothing was started')
    note('log after the refusals', before, rd('REH_LOG.md'))
    # what must pass: the rehearsal's own report
    run('P-3 end from the report of the rehearsal', REH, 'end', P('REH_LOG.md'), s, P('REH_END.json'), os.path.join(G, 'ev/POST_EXIT.json'), rel, want='\nWRITTEN')
    run('read back', REH, 'readback', P('REH_LOG.md'), P('REH_END.json'), want='READBACK OK end')
    j = json.loads(line_of('REH_END.json')[0])
    note('values of the end line', (0, 'complete', 'finish', 1, True, sha(open(rel, 'rb').read())), (j['exit_code'], j['outcome'], j['stage'], j['label_openings'], all(re.fullmatch('[0-9a-f]{64}', j[k]) for k in ('results_main_sha256', 'results_descriptive_sha256', 'server_log_sha256', 'access_record_sha256')), j['release_sha256']))
    keys('end line', 'REH_END.json', 1, ['start_line_sha256', 'release_sha256', 'report_sha256'])
    run('second end', REH, 'end', P('REH_LOG.md'), s, P('REH_x.json'), os.path.join(G, 'ev/POST_EXIT.json'), rel, rc=3, want='no open start line')
    run('start after the opening is used', REH, 'start', P('REH_LOG.md'), R, P('REH_x.json'), rc=3, want='the one opening of this purpose is used')
    # "not started" shown by the server: the start line of the rehearsal in a second log, closed with the report taken before the run
    w('N.md', before)
    run('not started, shown by the server', REH, 'end', P('N.md'), s, P('N_end.json'), '--not-started', os.path.join(G, 'NOT_STARTED_reh.json'), '门拒绝', want='\nWRITTEN')
    run('a new start after an unused one', REH, 'start', P('N.md'), R, P('N2.json'), want='\nWRITTEN')

else:
    # P-1
    w('A.md', OLD)
    run('P-1 must fail: the folder of the record is absent', FORMAL, 'start', P('A.md'), R, P('no_such_folder/r.json'), rc=3, want='the log was not touched')
    note('P-1 must fail: bytes of the log', len(OLD), len(rd('A.md')))
    run('P-1 the record is there already', FORMAL, 'start', P('A.md'), R, P('A.md'), rc=3, want='the log was not touched')
    run('P-1 start', FORMAL, 'start', P('A.md'), R, P('A.json'), want='\nWRITTEN')
    note('P-1 line once in the log, digest in the record', (1, True), times('A.md', 'A.json'))
    keys('start line', 'A.json', 0, ['mode'])
    a = line_of('A.json')[1]
    run('read back', FORMAL, 'readback', P('A.md'), P('A.json'), want='READBACK OK start ' + a)
    b = rd('A.md')
    run('P-1 must fail, end line: the folder of the record is absent', FORMAL, 'end', P('A.md'), a, P('no_such_folder/r.json'), '--unclear', 'x', rc=3, want='the log was not touched')
    note('P-1 must fail, end line: the log', b, rd('A.md'))

    def fails(how):
        def change(m):
            def put(log, add):
                if how == 'torn':
                    with open(log, 'ab') as f:
                        f.write(add[:100])
                raise OSError('injected')
            m.put = put
        return change
    for how, left in (('nothing written', b''), ('torn', None)):
        k = how.replace(' ', '_')
        w(k + '.md', OLD)
        inside('P-1 the write itself fails, ' + how, FORMAL, fails(how), 'start', P(k + '.md'), R, P(k + '.json'), rc=4, want='look with readback, do not write again')
        note('P-1 %s: the record holds the digest of the line meant' % how, True, sha(line_of(k + '.json')[0]) == line_of(k + '.json')[1])
        run('P-1 %s: readback finds it 0 times' % how, FORMAL, 'readback', P(k + '.md'), P(k + '.json'), rc=5, want='is in the log 0 times')
    run('P-1 torn: nothing more is written to that log', FORMAL, 'start', P('torn.md'), R, P('torn2.json'), rc=3, want='has no line end')

    # P-2
    def window(first, second=b'', twice=False, eat=False, touch=False):
        def change(m):
            real = m.put

            def put(log, add):
                with open(log, 'ab') as f:
                    f.write(first)
                if not eat:
                    real(log, add * (2 if twice else 1))
                with open(log, 'ab') as f:
                    f.write(second)
                if touch:
                    with open(log, 'r+b') as f:
                        f.write(b'!')
            m.put = put
        return change
    own = json.dumps({'kind': 'start', 'purpose': 'CL1005-WOMD-multi-object-single-read'}).encode() + b'\n'
    for k, c, rc, want in (('others_before_and_after', window(OTHER, OTHER + '文字\n'.encode('utf-8')), 0, '"lines of others added meanwhile": 3'), ('own_line_twice', window(b'', twice=True), 4, '"own line in the log": 2'),
                           ('own_line_missing', window(OTHER, eat=True), 4, '"own line in the log": 0'), ('glued_to_a_line_without_end', window(b'half a line'), 4, '"own line in the log": 0'),
                           ('an_earlier_byte_changed', window(b'', touch=True), 4, '"earlier bytes unchanged": false'), ('a_line_of_this_purpose_added', window(own), 4, '"of this purpose among them": 1')):
        w(k + '.md', OLD)
        inside('P-2 %s%s' % ('' if rc == 0 else 'must fail: ', k.replace('_', ' ')), FORMAL, c, 'start', P(k + '.md'), R, P(k + '.json'), rc=rc, want=want)
    run('P-2 others before and after: read back', FORMAL, 'readback', P('others_before_and_after.md'), P('others_before_and_after.json'), want='READBACK OK')
    run('P-2 own line twice: read back', FORMAL, 'readback', P('own_line_twice.md'), P('own_line_twice.json'), rc=5, want='2 times')

    # P-3, one field at a time on made-up reports
    rel = release(ROOT, CFG, a)
    w('REL.json', rel)
    rs = sha(rd('REL.json'))
    good = report(ROOT, 'real', CFG, rs, a)
    for k, v in (('mode', 'standin'), ('run_root', ROOT + '_x'), ('config_sha256', '0' * 64), ('release_sha256', '0' * 64), ('shared_log_start_line_sha256', '0' * 64)):
        w('P3_%s.json' % k, dict(good, run=dict(good['run'], **{k: v})))
        run('P-3 must fail: another %s' % k, FORMAL, 'end', P('A.md'), a, P('A_end.json'), P('P3_%s.json' % k), P('REL.json'), rc=3, want='the report is of another run: ' + k)
    w('P3_no_run.json', {k: v for k, v in good.items() if k != 'run'})
    run('P-3 must fail: the report does not say which run', FORMAL, 'end', P('A.md'), a, P('A_end.json'), P('P3_no_run.json'), P('REL.json'), rc=3, want='the report is of another run')
    w('REL_other.json', dict(rel, shared_log_start_line_sha256='0' * 64))
    w('P3_rel.json', dict(good, run=dict(good['run'], release_sha256=sha(rd('REL_other.json')))))
    run('P-3 must fail: the release of another start line', FORMAL, 'end', P('A.md'), a, P('A_end.json'), P('P3_rel.json'), P('REL_other.json'), rc=3, want='the release file is not bound to this start line')
    for k, v in (('zero_without_proof', dict(label_openings=0, disagreements=[])), ('zero_with_a_disagreement', dict(label_openings=0, unused_proof={'x': True})), ('two_openings', dict(label_openings=2)), ('no_openings', dict(label_openings=None)), ('false_openings', dict(label_openings=False))):
        w('P4_%s.json' % k, dict(good, **v))
        run('P-4 must fail: ' + k.replace('_', ' '), FORMAL, 'end', P('A.md'), a, P('A_end.json'), P('P4_%s.json' % k), P('REL.json'), rc=3, want='openings')
    ns = {'report': 'not_started', 'run': {'mode': 'real', 'run_root': ROOT, 'shared_log_start_line_sha256': a}, 'items': {'x': True}, 'label_openings': 0}
    w('NS_not_shown.json', dict(ns, items={'x': True, 'y': False}))
    run('P-4 must fail: not started, not shown', FORMAL, 'end', P('A.md'), a, P('A_end.json'), '--not-started', P('NS_not_shown.json'), 'x', rc=3, want='does not show that nothing was started')
    run('P-4 must fail: not started without a report', FORMAL, 'end', P('A.md'), a, P('A_end.json'), '--not-started', 'x', rc=3, want='report and a reason are needed')
    note('the log after all these refusals, and no record', (b, False), (rd('A.md'), os.path.exists(P('A_end.json'))))
    w('NS.json', ns)
    run('not started, shown: openings 0', FORMAL, 'end', P('A.md'), a, P('A_end.json'), '--not-started', P('NS.json'), '门拒绝：GPU0 空闲显存不足', want='"label_openings": 0')
    run('read back the end line', FORMAL, 'readback', P('A.md'), P('A_end.json'), want='READBACK OK end')
    run('the start line is closed now', FORMAL, 'readback', P('A.md'), P('A.json'), rc=5, want='is not open')
    run('a new start after an unused one', FORMAL, 'start', P('A.md'), R, P('A3.json'), want='\nWRITTEN')
    a3 = line_of('A3.json')[1]
    run('second start while the first is open', FORMAL, 'start', P('A.md'), R, P('none.json'), rc=3, want='has no end line')
    w('REL3.json', release(ROOT, CFG, a3))
    w('KILLED.json', report(ROOT, 'real', CFG, sha(rd('REL3.json')), a3))
    run('end after the process was ended by a signal', FORMAL, 'end', P('A.md'), a3, P('A3_end.json'), P('KILLED.json'), P('REL3.json'), want='"exit_code": "signal 9"')
    keys('end line', 'A3_end.json', 1, ['start_line_sha256', 'release_sha256', 'report_sha256', 'disagreements'])
    run('start after that', FORMAL, 'start', P('A.md'), R, P('none.json'), rc=3, want='is used or not known to be unused')

    # as in the second round
    line = line_of('A.json')[0]
    i = b.index(b'"scenarios": 5867') + 16
    w('A_one_byte.md', b[:i] + b'8' + b[i + 1:])
    run('one byte of the start line changed in a copy', FORMAL, 'readback', P('A_one_byte.md'), P('A.json'), rc=5, want='is in the log 0 times')
    w('A_crlf.md', b.replace(b'\n', b'\r\n'))
    run('line ends changed by another program, text unchanged', FORMAL, 'readback', P('A_crlf.md'), P('A.json'), want='READBACK OK')
    for nm, add, text in (('repeated start line', line + b'\n', 'is there twice'), ('broken line of this purpose', line[:-9] + b'\n', 'broken'), ('log ends without a line end', b'text', 'has no line end'), ('end line without a start line', b'{"kind": "end", "purpose": "CL1005-WOMD-multi-object-single-read", "start_line_sha256": "x"}\n', 'has no start line')):
        f = w(nm.replace(' ', '_') + '.md', b + add)
        run(nm, FORMAL, 'start', f, R, P('none.json'), rc=3, want=text)
        note(nm + ': the refused log', b + add, rd(nm.replace(' ', '_') + '.md'))
    w('B.md', OLD)
    run('start, other log', FORMAL, 'start', P('B.md'), R, P('B.json'), want='\nWRITTEN')
    run('evidence lost: unknown stays unknown', FORMAL, 'end', P('B.md'), line_of('B.json')[1], P('B_end.json'), '--unclear', '采证目录缺失', want='"label_openings": "未知"')
    run('start after an unknown one', FORMAL, 'start', P('B.md'), R, P('none.json'), rc=3, want='is used or not known to be unused')
    run('ruling digest malformed', FORMAL, 'start', P('B.md'), 'abc', P('none.json'), rc=3, want='digest of the owner ruling')
    run('log absent', FORMAL, 'start', P('no_such.md'), R, P('none.json'), rc=3, want='log not readable')
    note('no record was left by a refusal', False, os.path.exists(P('none.json')))
print('TEST_SHARED_LOG', sys.argv[1], n, 'checks', 'FAIL' if bad else 'PASS')
sys.exit(1 if bad else 0)
