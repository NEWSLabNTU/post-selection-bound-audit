"""The six properties of dispatch CL1038, each a function of recorded evidence.  Returns the list of violations; empty = the property holds.
runs: one row per program run (seed, segment, name, start, end), written by the stand-in programs.
chain: the events of the waiter of seed 06's later segments."""
MAIN = ('reference', 'actions')
NOISE = ('zero_gates', 'positive')
MISSING = 'no release file with sidecar'


def m1(runs, ready, seed):
    """After `ready` (the landing and the CPU preflight of `seed` are there and the pause was asked for) no zero gate and no positive set of any
    seed starts before both main segments of `seed` have started."""
    both = [r['start'] for r in runs if r['seed'] == seed and r['segment'] in MAIN]
    last = max(both) if len(both) == 2 else float('inf')
    return ['%s of seed %d started before the main segments of seed %d' % (r['name'], r['seed'], seed) for r in runs
            if r['segment'] in NOISE and ready < r['start'] < last]


def m2(chain, release_sha256, done=12):
    """The first `done` segments of the chain ran once, in order, ended rc 0 and sealed; the release in place is the launched one."""
    bad = []
    started = [e['n'] for e in chain if e['kind'] == 'segment_start']
    ended = [e for e in chain if e['kind'] == 'segment_end']
    want = list(range(done))
    if started != want:
        bad.append('segments started: %s' % started)
    if [e['n'] for e in ended] != want or any(e['rc'] or not e['sealed'] for e in ended):
        bad.append('segments not ended well: %s' % [(e['n'], e['rc'], e['sealed']) for e in ended])
    if [e['release_sha256'] for e in chain if e['kind'] == 'launch'] != [release_sha256]:
        bad.append('the release in place is not the launched one')
    return bad


def m3(runs):
    """No two program runs of ours overlap on the card."""
    rows = sorted(runs, key=lambda r: r['start'])
    return ['%s and %s overlap' % (a['name'], b['name']) for i, a in enumerate(rows) for b in rows[i + 1:] if b['start'] < a['end']]


def m4(chain, after):
    """The chain stands after segment `after`: that one ended, no later one started, and the last event says the release file is missing."""
    started = [e['n'] for e in chain if e['kind'] == 'segment_start']
    ended = [e['n'] for e in chain if e['kind'] == 'segment_end']
    bad = []
    if max(started, default=None) != after or max(ended, default=None) != after:
        bad.append('last started %s, last ended %s' % (max(started, default=None), max(ended, default=None)))
    if not chain or chain[-1]['kind'] != 'state' or chain[-1]['release'] != MISSING:
        bad.append('the waiter does not report a missing release file')
    return bad


def m5(chain, alive, exit_status, held_seconds, at_least):
    """While held the waiter neither ends nor writes a failure, however long."""
    bad = []
    if not alive:
        bad.append('the waiter has ended')
    if exit_status is not None:
        bad.append('EXIT.json says %s' % exit_status)
    if any(e['kind'] in ('stopped', 'test_end', 'done') for e in chain):
        bad.append('the waiter recorded an end')
    if held_seconds < at_least:
        bad.append('held for %.0f s, less than %.0f s' % (held_seconds, at_least))
    return bad


OWN = {'seed', 'landing', 'landing_manifest_sha256', 'checkpoint', 'checkpoint_sha256', 'config', 'config_sha256', 'output', 'reference', 'reference_seal_sha256'}


def m6(new, old):
    """A later seed's two main segments against seed 06's.  new, old: dict(reference=release, actions=release, allocator=dict(reference=, actions=),
    threshold=dict(peak_reserved_bytes, context_mib, margin_mib))."""
    bad = []
    for k in MAIN:
        if new[k]['code_manifest_sha256'] != old[k]['code_manifest_sha256']:
            bad.append(k + ': another code manifest')
        a, b = new[k]['segments'][0], old[k]['segments'][0]
        if a['segment'] != k or b['segment'] != k or set(a) != set(b) or any(a[x] != b[x] for x in set(a) - OWN):
            bad.append(k + ': parameters differ beyond the seed\'s own')
        if any(a[x] == b[x] for x in ('seed', 'landing_manifest_sha256', 'checkpoint_sha256', 'config_sha256')):
            bad.append(k + ': not the seed\'s own checkpoint, config and manifest')
        if not new['allocator'][k] or new['allocator'][k] != old['allocator'][k]:
            bad.append(k + ': another allocator setting')
    if new['reference']['card'] != old['reference']['card']:
        bad.append('reference: another threshold')
    for side in (new, old):
        t = side['threshold']
        if (-(-t['peak_reserved_bytes'] // 2 ** 20) + t['context_mib'] + t['margin_mib'] + 15) // 16 * 16 != side['actions']['card']['min_free_mib']:
            bad.append('actions: the threshold does not follow the rule')
    if any(new['threshold'][x] != old['threshold'][x] for x in ('context_mib', 'margin_mib')):
        bad.append('actions: another rule for the threshold')
    return bad
