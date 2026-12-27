"""Random sequences of finish() with random refused writes, random faults inside the analyses and good, short, broken or missing streams,
from seeds of seven kinds. After each call the sealed bytes decide what is open, not unfinished().  Usage: fuzz7.py <kind> <orig|fixed> <seconds> <rng>"""
from common7 import *
kind, mode, budget, rs = sys.argv[1], sys.argv[2], float(sys.argv[3]), int(sys.argv[4])
if mode == 'fixed':                                # the smallest change: remember which document the last sealed record holds
    def store(out, private, arms):
        out.__dict__.setdefault('stored', {})
        for arm in arms:
            before = len(out.receipts)
            staged.keep(out, private, arm, lambda: staged.supplement_record(out, getattr(out, staged.WHERE[arm]), arm[0]))
            if len(out.receipts) > before: out.stored[arm] = getattr(out, staged.WHERE[arm])
    def unfinished(out):
        arms = ('F_product', 'F_statistics') + staged.THREE + (('C_product', 'C_profile') if 'C' in out.receipts else ())
        s = out.__dict__.setdefault('stored', {})
        return [a for a in arms if staged.kept(out.receipts, a) is None or a in staged.WHERE and (
                s.get(a) is not getattr(out, staged.WHERE[a]) or not staged.settled(getattr(out, staged.WHERE[a])))]
    staged.store, staged.unfinished = store, unfinished
tag = '%s_%s_%d' % (kind, mode, rs)
good, broken, cert, ref, refuse = True, False, True, 's06', ()
if kind == 'streams': [patch(f) for f in ('paths_stream', 'bias_stream', 'ends_stream')]
if kind == 'nowrite': refuse = lambda n: n not in ('F', 'C')
if kind == 'refused': good, ref, refuse = False, 's06_refused', ('F_product', 'F_product_2'); [patch(f) for f in ('bias_stream', 'ends_stream')]
if kind == 'refused_nowrite': good, ref, refuse = False, 's06_refused', lambda n: n != 'F'
if kind == 'Cbroken': broken = True; patch('paths_compute'); patch('ends_call'); refuse = ('F_statistics', 'F_statistics_2', 'F_profile', 'F_profile_2')
if kind == 'nocert': cert = False; patch('paths_call'); patch('bias_compute'); refuse = ('F_product', 'F_product_2')
if kind == 'late': patch('cert_stream'); refuse = ('C_product', 'C_product_2')
if kind == 'oncefail': patch('ends_compute'); patch('cert_call'); refuse = ('F_endpoint', 'C_profile', 'F_product')
z, box, reads = run('fz_' + tag, good=good, refuse=refuse, broken=broken, cert=cert)
reset()
start = snap(z)
rng = random.Random(rs)
problems, calls, seqs, wrong = {}, 0, 0, 0
assert set(staged.unfinished(z)) == set(truly_open(z, Files(box), good)), 'at the start'
t0 = time.time()
def take(stream, k):
    for i, x in enumerate(stream):
        if i == k: return
        yield x
while time.time() - t0 < budget:
    seqs += 1
    z = snap(start); files = Files(box); story = []
    for step in range(rng.randint(1, 4) + 1):
        if not staged.unfinished(z): break
        final = step and rng.random() < .3 or step == 4
        faults = [] if final else [f for f in ('paths_compute', 'paths_call', 'ends_compute', 'ends_call', 'bias_compute', 'bias_call', 'cert_call',
                                               'paths_stream', 'bias_stream', 'ends_stream', 'cert_stream') if rng.random() < .15]
        p = 0 if final else rng.choice([0, .5, .8, 1])
        streams = 'both' if final else rng.choice(['none', 'again', 'cert', 'both', 'again short', 'both cert short', 'again breaks', 'both cert breaks'])
        for f in faults: patch(f, rng.randint(1, 25))
        rule = lambda name, _s=rng.random(): random.Random('%s%s' % (_s, name)).random() < p
        later = Box(HERE / 'runs' / ('fz_%s_%d_%d' % (tag, seqs, step)), rule)
        files.boxes.append(later)
        a = F2(good=good) if 'again' in streams or 'both' in streams else None
        c = C2(good=good) if 'cert' in streams or 'both' in streams else None
        if streams == 'again short': a = take(a, 24)
        if streams == 'again breaks': a = d.broken(a, rng.randint(0, 24))
        if streams == 'both cert short': c = take(c, 24)
        if streams == 'both cert breaks': c = d.broken(c, rng.randint(0, 24))
        before = (dict(z.receipts), dict(z.unrecorded), z.projection, z.profile, z.endpoint, z.profile_C, z.held, z.held.rows, z.held.beside_F)
        open0 = staged.unfinished(z)
        raised = None
        try: left = staged.finish(z, later, d.draws, a, c)
        except Exception as e: raised = type(e).__name__; left = staged.unfinished(z)
        reset(); calls += 1
        story.append((streams, faults, p, raised, left))
        now = truly_open(z, files, good)
        def bad(what): problems.setdefault(what, []).append(story[:])
        if set(left) != set(now): bad('named %s but open %s' % (sorted(set(left) - set(now)), sorted(set(now) - set(left))))
        if (z.held is None) != (not left): bad('held does not follow')
        if raised:
            after = (dict(z.receipts), dict(z.unrecorded), z.projection, z.profile, z.endpoint, z.profile_C, z.held, z.held.rows, z.held.beside_F)
            if before[:2] != after[:2] or any(x is not y for x, y in zip(before[2:], after[2:])) or list(later.base.iterdir()): bad('a raising stream left a trace')
            if not any(w in streams for w in ('short', 'breaks')): bad('raised without a bad stream: ' + raised)
        # every sealed product record and every complete document holds the bytes of the good run
        for k in z.receipts:
            arm = next((x for x in GOODARMS if k == x or k.startswith(x + '_') and k[len(x) + 1:].isdigit()), None)
            if arm is None: continue
            b = files.read(k)
            doc = json.loads(b.split(b'\n', 1)[0]).get('document')
            if doc is None or doc['status'] == 'complete' or doc['failure']['category'] == 'usability_gate':
                if b.replace(('"arm":"%s"' % k).encode(), ('"arm":"%s"' % arm).encode(), 1) != (SEALED / ref / arm).read_bytes():
                    if (SEALED / ref / arm).exists(): bad('sealed complete, other bytes: ' + arm)
        if final and left: bad('a clean finish with both streams leaves %s' % left)
        if final and bytes_as_good(z, files, ref) and not broken and cert: bad('after a clean finish not the good bytes: %s' % bytes_as_good(z, files, ref))
        if final: break
print('%s %s: %d sequences, %d calls of finish(), truth streams read once: %s' % (kind, mode, seqs, calls, reads['F'] == d.n))
for w, s in sorted(problems.items(), key=lambda x: -len(x[1])):
    short = min(s, key=len)
    print('  PROBLEM %3d x %s\n      shortest: %s' % (len(s), w, short))
print('  problems:', sum(map(len, problems.values())))
