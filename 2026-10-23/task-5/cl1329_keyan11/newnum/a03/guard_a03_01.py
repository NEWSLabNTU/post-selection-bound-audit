"""PC-only guard of the DenseTNT K6 number a03. Same checks as the a02 guard (cl1324_keyan10/work/guard_a02_r2.py),
on build r2. It writes the stage release and the grant, and checks the proposal. It opens no site.
Modes:
  stage                 writes r2/stage_a03.json       (issue window 30 min, hand-over window 60 min, terminal 72 h)
  grant                 writes r2/grant_a03.json       (validity 230400 s minus 30 s for clock differences)
  go                    checks both bind answers and the proposal, prints the digest pc24.py issue must be given
  replay <event> <stage json> <grant json>   applies the same fact checks to the closed a02 files, writes nothing
"""
import hashlib, json, secrets, sys, time
from pathlib import Path

HERE = Path(__file__).resolve().parent
T = HERE.parents[2]
K = HERE / 'r2'
D = K / 'e9_a03'
EVENT = D / 'event'
VERDICT = 'VERDICT_r2.txt'
BUNDLE = '52e6a21c2bffa71d0a2780bcd49b98470f797ef2979d569ad5d9926c610d5c81'
A = T / 'cl1324_keyan10'
LOG = T / 'cl131_post_seed2_tools/phase_b/ssh_log'
REFS = '4e9f6b40aadf9dcd3c115b975b289f64f4d1136d9b6e62786b22bd967fc781bb'
KIT = ('worker24.py', 'pair24.py', 'dependencies24.py', 'admin24.py', 'leg24.py', 'activation24.py', 'custody24.py', 'pc24.py')
HOSTS = ['118', '241']


def need(ok, what):
    if not ok:
        raise SystemExit('GUARD HOLD: ' + what)


def wire(v):
    return json.dumps(v, sort_keys=True, ensure_ascii=False, allow_nan=False).encode()


def sha(b):
    return hashlib.sha256(b).hexdigest()


def ident(v):
    return sha(wire(v))


def h(p):
    return sha(Path(p).read_bytes())


def get(p):
    raw = Path(p).read_bytes()
    v = json.loads(raw)
    need(wire(v) == raw, 'canonical form of ' + str(p))
    return v


def save(p, v):
    with Path(p).open('xb') as f:
        f.write(wire(v))
    need(get(p) == v, 'read-back')
    print(Path(p).name, h(p))


def pins():
    info = json.loads((K / 'BUILD.json').read_bytes())
    for root, key in ((K / 'numeric_a03', 'numeric'), (K / 'oracle_a03', 'coverage_code')):
        need(h(root / 'FILES.json') == info['bind'][key], key)
        for n, v in json.loads((root / 'FILES.json').read_bytes()).items():
            need(h(root / n) == v, n)
    need(h(K / 'LINKS_a03.tsv') == info['bind']['links'], 'links')
    for line in (K / 'LINKS_a03.tsv').read_text('utf-8').splitlines():
        role, n, dig, path = line.split('\t')
        need(h(T / path) == dig, n)
    bundle = ident({n: h(D / n) for n in KIT})
    need(bundle == BUNDLE == info['bundle'], 'bundle')
    need(h(T / info['remedy_file']) == info['bind']['remedy'] and h(T / info['request_file']) == info['bind']['remedy_request'], 'owner files')
    need(h(T / info['predecessor_file']) == info['bind']['predecessor'], 'predecessor')
    return info


def facts_of(v, event):
    facts, sess = {}, {}
    for host in HOSTS:
        s, f = get(event / ('stage%s.json' % host)), get(event / ('start%s.json' % host))
        need(all(s[k] == c for k, c in v.items()), 'session fields ' + host)
        need(f['host'] == s['host'] == host and f['session'] == ident(s), 'host and session ' + host)
        need(all(f[k] == s[k] for k in ('entry', 'environment', 'host_identity', 'attempt', 'seconds', 'pairs', 'activation', 'code')), 'fact fields ' + host)
        need(sorted(f['offers']) == sorted(v['pairs']) and f['pid'] > 1 and f['issued_at'] + v['seconds'] >= v['handoff_by'], 'offers and window ' + host)
        facts[host], sess[host] = ident(f), ident(s)
    one, two = get(event / 'start118.json'), get(event / 'start241.json')
    need(ident(two['event']) == v['activation'], 'activation')
    for k, o in one['rows'].items():
        a = two['event']['binding']['seeds'][k]
        need(o['grant']['build'] == a['build'] and all(o[x] == a[x] for x in ('B2_admin', 'ack', 'anchor')), 'seed ' + k)
    need(len(one['rows']) == 3, 'three seeds')
    return facts, sess


def check_go(v, g, facts, sess, event, issued_ok=False):
    need(g['facts'] == facts and g['sessions'] == sess, 'grant facts')
    a = get(event / 'bind241.json')
    need(a == get(event / 'bind118.json') and a['authorization'] == ident(g) and a['sessions'] == sess, 'bind answers')
    need(len(set(a['plans'])) == 3 and (issued_ok or not (event / 'issue.json').exists()), 'plans, not issued before')
    go = get(event / 'proposed.json')
    need(go['prepared'] == ident(a) and go['grant'] == ident(g) and go['both'] == HOSTS and go['deadline'] == v['handoff_by'], 'proposal')
    need(sorted(go['argv']) == HOSTS and len(set(go['argv'].values())) == 2, 'argv')
    return ident(go), a['configuration']


def main():
    mode = sys.argv[1]
    if mode == 'replay':
        event, stage, grant = (Path(x) for x in sys.argv[2:5])
        v, g = get(stage), get(grant)
        need(v == get(event / 'permit.json'), 'permit')
        facts, sess = facts_of(v, event)
        pin, conf = check_go(v, g, facts, sess, event, True)
        need(pin == ident(get(event / 'issue.json')), 'the proposal the guard accepts is the one that was issued')
        print('REPLAY PASS', pin)
        return
    info = pins()
    if mode == 'stage':
        need(not EVENT.exists() and not (K / 'stage_a03.json').exists(), 'no earlier stage')
        text = (K / VERDICT).read_text('utf-8')
        need(BUNDLE in text and info['bind']['numeric'] in text, 'verdict names the build')
        for n in (9697, 9700):
            q = LOG / ('%d_10.4.42.241' % n)
            m = json.loads((q / 'meta.json').read_bytes())
            need(m['rc'] == 0 and h(q / 'stdout.txt') == m['stdout_sha256'], 'record %d' % n)
        need((LOG / '9697_10.4.42.241/stdout.txt').read_text('utf-8').split('B5_EVIDENCE_ONLY ')[1].split()[0] == info['bind']['B5'], 'B5')
        need((LOG / '9700_10.4.42.241/stdout.txt').read_text('utf-8').split('ACTIVATED_ONLY ')[1].split()[0] == info['bind']['activation'], 'activation')
        now = int(time.time())
        v = dict(info['bind'], verdict=VERDICT, review=h(K / VERDICT), bundle=BUNDLE, seconds=7200,
                 pairs={str(s): secrets.token_hex(32) for s in range(20261006, 20261009)},
                 issue_by=now + 1800, handoff_by=now + 3600, terminal_by=now + 259200)
        old = set()
        for n in ('stage_e9.json', 'stage_a02.json'):
            old |= set(get(A / 'dense' / n)['pairs'].values())
        need(not set(v['pairs'].values()) & old, 'fresh pair values')
        need(set(v) == set(get(A / 'dense/stage_a02.json')), 'same fields as the a02 release')
        save(K / 'stage_a03.json', v)
        return
    v = get(K / 'stage_a03.json')
    need(v == get(EVENT / 'permit.json') and v['bundle'] == BUNDLE and time.time() < v['issue_by'], 'permit and window')
    facts, sess = facts_of(v, EVENT)
    if mode == 'grant':
        refs = h(next((K / 'numeric_a03').rglob('train_refs.json')))
        need(refs == REFS, 'refs')
        g = dict(v, ruling=v['owner'], prior='unspent', cpus=list(range(24)), reserve_ram=24 << 30, refs=refs,
                 expires_ns=time.time_ns() + (230400 - 30) * 10**9, sessions=sess, facts=facts)
        need(g['expires_ns'] < v['terminal_by'] * 10**9, 'validity ends before the terminal time')
        need(set(g) == set(get(A / 'dense/grant_a02.json')), 'same fields as the a02 grant')
        save(K / 'grant_a03.json', g)
    elif mode == 'go':
        pin, conf = check_go(v, get(K / 'grant_a03.json'), facts, sess, EVENT)
        print('proposed', pin, 'configuration', conf)
    else:
        raise SystemExit('mode')


if __name__ == '__main__':
    main()
