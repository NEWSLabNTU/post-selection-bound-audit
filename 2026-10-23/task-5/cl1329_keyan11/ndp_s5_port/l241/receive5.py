"""NDPNet S5 p01 end receipt (research 11, PC, 2026-12-22).  Administrative only.

Verifies one ssh_log collection made with collect_end_s5.sh against the launch record (ssh_log #10564) and the grant:
three lane exit codes, 107 groups in the fixed lanes, the 20 bucket use records, the 19 packet records with each
packet's size and digest, and E9.json's digest equal to the seal lane C logged.  Never sees the content of a packet
or of E9.json (the collection prints sizes and digests only).  Any mismatch raises ValueError naming the item.

usage: receive5.py <ssh_log number> <stdout sha256 from the ssh_log result>
"""
import hashlib, json, re, sys
from pathlib import Path

HOME = Path(__file__).resolve().parent
T5 = HOME.parents[2]
LOG = T5 / 'cl131_post_seed2_tools/phase_b/ssh_log'
LAUNCH = 10564
LAUNCH_STDOUT = '0507206d9a7f9bfa9f7755003b7bb1d510057e2cf47bbd64d6ae0d53c525d976'
GRANT = '8e4d6043b68000b2d742c8055b9a6189373711e3fe3fd0a5a4c1b6239075a9ac'
ATTEMPT = 'E9-S5-125705-p01'
ROOT = '/home/thsxw/cl1330_ndp_s5_E9-S5-125705-p01'
EMPTY = 'e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855'
LANES = dict(A=(1, 4, 5, 6, 7, 8, 9), B=(2, 10, 11, 12, 13, 14, 15), C=(3, 16, 17, 18, 19, 0))
GROUPS = dict(A=36, B=36, C=35)
KINDS = {'start', 'cache', 'claim', 'group', 'decision', 'packet', 'peers', 'reduced', 'closed'}
HEX = re.compile('[0-9a-f]{64}')


def need(ok, label):
    if not ok:
        raise ValueError(label)


def sha(b):
    return hashlib.sha256(b).hexdigest()


def read(log, n, request, stdout):
    folder = log / (str(n) + '_10.4.42.241')
    m = json.loads((folder / 'meta.json').read_bytes())
    need(m['n'] == n and m['host'] == '10.4.42.241' and m['rc'] == 0, 'site call')
    need(request is None or m['request_sha256'] == request, 'request')
    need(m['stderr_sha256'] == EMPTY and sha((folder / 'stderr.txt').read_bytes()) == EMPTY, 'stderr')
    raw = (folder / 'stdout.txt').read_bytes()
    need(sha(raw) == m['stdout_sha256'] and (stdout is None or stdout == m['stdout_sha256']), 'stdout digest')
    return raw.decode('utf-8').splitlines()


def launched(log):
    """Lane -> computing process id, from the lanes' own start lines in the launch read-back."""
    lines = read(log, LAUNCH, None, LAUNCH_STDOUT)
    pids = {}
    for x in lines:
        if x.startswith('{"at_ns"') and '"t":"start"' in x:
            r = json.loads(x)
            need(r['attempt'] == ATTEMPT and r['context'] == GRANT and r['lane'] not in pids, 'launch start line')
            pids[r['lane']] = r['pid']
    need(sorted(pids) == ['A', 'B', 'C'], 'launch lanes')
    return pids


def parse(lines):
    need(lines[0].startswith('COLLECT ') and lines[-1] == 'END', 'collection frame')
    out = dict(root=None, lanes={}, used={}, done={}, pkl={}, e9=None, proc=None)
    lane = None
    for x in lines[1:-1]:
        head, _, rest = x.partition(' ')
        if head == 'ROOT':
            need(out['root'] is None, 'root line')
            out['root'] = rest
        elif head == '==':
            name = rest.split()[-1]
            need(rest == 'LANE ' + name and name in LANES and name not in out['lanes'], 'lane header')
            lane = out['lanes'][name] = dict(exit=None, state=None, stages=None, log=[])
        elif head in ('EXIT', 'STATE', 'STAGES', 'LOG'):
            need(lane is not None, 'line outside a lane')
            if head == 'LOG':
                lane['log'].append(json.loads(rest))
            else:
                key = head.lower()
                need(lane[key] is None, 'repeated ' + key)
                lane[key] = rest
        elif head in ('USED', 'DONE', 'PKL'):
            lane = None
            b, _, value = rest.partition(' ')
            need(re.fullmatch('b[0-9]{2}', b) is not None, 'bucket name')
            table = out[head.lower()]
            need(int(b[1:]) not in table, 'repeated ' + x[:9])
            table[int(b[1:])] = value
        elif head == 'E9':
            need(out['e9'] is None, 'E9 line')
            out['e9'] = rest
        elif head == 'PROC':
            out['proc'] = rest
        else:
            raise ValueError('unknown line ' + head[:20])
    return out


def verify(n, stdout, log=LOG, expect=None):
    if expect is None:
        expect = dict(root=ROOT, context=GRANT, attempt=ATTEMPT, pids=launched(log),
                      request=sha((HOME / 'collect_end_s5.sh').read_bytes()))
    c = parse(read(log, n, expect['request'], stdout))
    need(c['root'] == expect['root'] and sorted(c['lanes']) == ['A', 'B', 'C'], 'root and lanes')
    owner = {j: L for L, js in LANES.items() for j in js}
    need(sorted(owner) == list(range(20)), 'fixed plan')
    need(sorted(c['used']) == list(range(20)), 'use records listed')
    need(sorted(c['done']) == sorted(c['pkl']) == list(range(1, 20)), 'packet records listed')
    e9 = c['e9'].split()
    need(len(e9) == 2 and e9[0].isdigit() and int(e9[0]) > 0 and HEX.fullmatch(e9[1]) is not None, 'E9 record')
    need(c['proc'] == '0', 'process still running')
    result = dict(attempt=expect['attempt'], lanes={}, buckets=20, e9_bytes=int(e9[0]), e9_sha256=e9[1])
    for L, lane in sorted(c['lanes'].items()):
        pid = expect['pids'][L]
        need(lane['exit'] not in (None, 'none'), L + ' exit record')
        x = json.loads(lane['exit'])
        need(x['lane'] == L and x['pid'] == pid and x['rc'] == 0, L + ' exit')
        need(lane['state'] == 'empty', L + ' state line')
        need(lane['stages'] is not None and lane['stages'].isdigit(), L + ' stage count')
        logs = lane['log']
        kinds = [r['t'] for r in logs]
        need(set(kinds) <= KINDS and all(r['lane'] == L for r in logs), L + ' log kinds')
        for k in ('start', 'cache', 'decision', 'closed'):
            need(kinds.count(k) == 1, L + ' one ' + k)
        start = logs[kinds.index('start')]
        need(kinds[0] == 'start' and start['pid'] == pid and start['context'] == expect['context'] and
             start['attempt'] == expect['attempt'] and tuple(start['buckets']) == LANES[L] and
             start['groups'] == GROUPS[L], L + ' start')
        groups = [r for r in logs if r['t'] == 'group']
        need([r['done'] for r in groups] == list(range(1, GROUPS[L] + 1)) and
             all(r['of'] == GROUPS[L] for r in groups), L + ' groups')
        need([r['bucket'] for r in logs if r['t'] == 'claim'] == list(LANES[L]), L + ' claims')
        d = logs[kinds.index('decision')]
        need(d['choice'] == 'continue' and d['groups'] == GROUPS[L] and kinds.index('decision') > kinds.index('group'),
             L + ' decision')
        closed = logs[kinds.index('closed')]
        need(kinds[-1] == 'closed' and closed['groups'] == GROUPS[L], L + ' closed')
        own_packets = [j for j in LANES[L] if j]
        need([r['bucket'] for r in logs if r['t'] == 'packet'] == own_packets, L + ' packets')
        for r in logs:
            if r['t'] == 'packet':
                need(c['pkl'][r['bucket']] == '%d %s' % (r['bytes'], r['sha256']), L + ' packet b%02d' % r['bucket'])
        reduced = [r for r in logs if r['t'] == 'reduced']
        if L == owner[0]:
            need(len(reduced) == 1 and reduced[0]['groups'] == 107 and reduced[0]['seal'] == e9[1], L + ' reduction')
        else:
            need(not reduced, L + ' reduction outside bucket 0')
        result['lanes'][L] = dict(rc=x['rc'], groups=closed['groups'], first_group_s=d['first_group_s'],
                                  estimate_s=d['estimate_s'], elapsed_s=closed['elapsed_s'], cpu_s=closed['cpu_s'],
                                  peak_bytes=closed['peak_bytes'], maxrss_kib=x.get('maxrss_kib'))
    for j in range(20):
        u = json.loads(c['used'][j])
        L = owner[j]
        need(u['bucket'] == j and u['lane'] == L and u['pid'] == expect['pids'][L] and
             u['context'] == expect['context'], 'use record b%02d' % j)
    for j in range(1, 20):
        d = json.loads(c['done'][j])
        size, digest = c['pkl'][j].split()
        need(d['bucket'] == j and d['lane'] == owner[j] and d['context'] == expect['context'] and
             d['bytes'] == int(size) and d['sha256'] == digest, 'packet record b%02d' % j)
    result['groups'] = sum(v['groups'] for v in result['lanes'].values())
    need(result['groups'] == 107, 'group total')
    return result


if __name__ == '__main__':
    print(json.dumps(verify(int(sys.argv[1]), sys.argv[2]), sort_keys=True))
