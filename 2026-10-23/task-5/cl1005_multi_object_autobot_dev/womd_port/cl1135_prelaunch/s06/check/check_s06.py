"""All items of the plan CL1174 from the raw outputs, expected beside observed.  usage: check_s06.py"""
import hashlib
import json
import re

G = 'fetched/'
rd = lambda p: open(p, encoding='utf-8').read()  # noqa: E731
H = lambda p: hashlib.sha256(open(p, 'rb').read()).hexdigest()  # noqa: E731
n = bad = 0


def eq(k, want, got):
    global n, bad
    n, bad = n + 1, bad + (want != got)
    print('%s | expected %s | observed %s | %s' % (k, str(want)[:500], str(got)[:500], 'OK' if want == got else 'DIFFERENT'))


def tally(x):
    return len(re.findall(r'\| OK$', x, re.M)), len(re.findall(r'\| DIFFERENT$', x, re.M))


a, b = rd(G + 'chain_a.log'), rd(G + 'chain_b.log')
part = lambda x, p, q: x.split(p, 1)[1].split(q, 1)[0]  # noqa: E731
eq('gate unit cases', (13, 0), tally(part(a, '== unit cases of the gate', '== R-1 the report first')))
eq('R-1 the report first, then outer and late inner call', (7, 0), tally(part(a, '== R-1 the report first', '== R-1 report and start at the same time, the report before')))
eq('R-1 report and start at the same time, both orders', (6, 0), tally(part(a, '== R-1 report and start at the same time, the report before', '== R-2 a real start')))
eq('R-2 a real start with the process number taken away, and PROCESS.txt and EXIT only', (2, 0), tally(part(a, '== R-2 a real start', '\nclean |')))
eq('R-2 not started cases, old and new', (26, 0), tally('\nclean |' + part(a, '\nclean |', '== R-3')))
eq('R-3 another run folder refused before reading, own one read', (7, 0), tally(part(a, '== R-3', 'names that begin')))
eq('part one reached its end', (1, 0), (a.count(' chain a end'), a.count('CHAIN STOP')))
eq('part two: keep 1, keep 2, second start, marks, numbers', (12, 0), tally(b))
eq('part two reached its end', (1, 0), (b.count(' chain b end'), b.count('CHAIN STOP')))
for f, w, k in (('LOG_FIRST', 'first', 2), ('LOG_SECOND', 'second', 7), ('LOG_THIRD', 'third', 6)):
    x = rd('records/%s.txt' % f)
    eq('made-up log on the PC, %s' % w, (k, 0, True), (*tally(x), 'TEST_LOG %s %d checks PASS' % (w, k) in x))
j = json.loads(rd(G + 'ev/POST_EXIT.json'))
eq('the whole run: openings, exit, disagreements, last stage, start line, release', (1, 0, [], json.loads(rd('records/log_s06/L2.json'))['line_sha256'], H(G + 'RELEASE_2.json')),
   (j['label_openings'], j['4_exit']['raw'], j['disagreements'], j['run']['shared_log_start_line_sha256'], j['run']['release_sha256']))
eq('the whole run: evidence', 'EVIDENCE COMPLETE', rd(G + 'ev/EVIDENCE_CHECK.txt').strip().split('\n')[-1])
d = [(x, y) for x, y in zip(rd('../s05/stage/call_formal.sh').split('\n'), rd('stage/call_formal.sh').split('\n')) if x != y]
eq('call_formal.sh against the third version: changed lines', ['COMMON=/home/thsxw/cl131/cl1005_multiobj/womd/cl1135/s06/wmo_start_common.sh', '[ "$(sha256sum "$COMMON" 2>/dev/null | cut -c1-64)" = %s ] ' % H('stage/wmo_start_common.sh')], [y.split('||')[0] for _, y in d])
eq('files equal to the third version', [True] * 4, [H('stage/' + f) == H('../s05/stage/' + f) for f in ('shared_log.py', 'make_release.py', 'fill_ruling_sha.py', 'verify_release.py')])
eq('files on 241 equal to stage/', {f: H('stage/' + f) for f in ('call_rehearsal.sh', 'wmo_start_common.sh', 'wmo_evidence.py', 'verify_release.py')}, {y: x for x, y in (z.split() for z in rd(G + 'PLACED.txt').strip().split('\n'))})
eq('env.sh, frozen package, formal config', ['a5f698b3da720bc8fca7e2fa6fe30019059bb1843de807a2eb4d0faa5a239425', 'c870ea671892d7ed1a2df2c4b809cb251d54ce3715c436e1d327d080ef3cec73', '071916e9845e64e12cfd5260c0aa7dbb59327be76984c60e44f762fc74873d77'], re.findall(r'^[0-9a-f]{64}', rd(G + 'V4.txt'), re.M))
eq('formal folders', '', rd(G + 'FORMAL.txt'))
eq('own processes left', '', rd(G + 'STILL_RUNNING.txt'))
new, old = rd('records/AB_RUN.txt'), rd('../s03/records/ABC_RUN.txt')
eq('A and B', (1, 1, 'A rc=0', 'B rc=0'), (len(re.findall('^A PASS$', new, re.M)), len(re.findall('^B PASS$', new, re.M)), *re.findall(r'^[AB] rc=\d+$', new, re.M)))
pick = lambda x: re.findall(r'^   (?:sha256|states_sha256|files|newest_ctime|bytes) .*$', x, re.M)  # noqa: E731
eq('A and B: digests, numbers and newest times equal to those of 01:27', (11, pick(old)), (len(pick(new)), pick(new)))
eq('signature record and filled release maker on 241', [True, True], ['85f3acd5b83b2395bf42b8192bed4320bc78c0656930e71e6f13d1ac177104af' in new, 'eca61d950a57d97a5f6361d47812002300932eb6fa3f63f805f8bd789dc28721' in new])
print('CHECK_S06 %d items, %d different %s' % (n, bad, 'PASS' if not bad else 'FAIL'))
