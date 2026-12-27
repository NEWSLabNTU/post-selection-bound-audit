"""Rehearsal of recover118_08.py on 118 with stand-ins (CPU; NAS rehearsal folder only). Usage: python3 -B rehearse_recover118.py
Internal: --orig <cfg> <spec> and --recover <cfg> <spec> run the unmodified program file with I/O errors injected from outside.
The original failure is produced by the real handoff118_08.py. Random weight of the real size. Deletes nothing itself.
spec for --orig: none | mkdir | link1 | link2 | link3 | link3after (the link works, then the error is reported).
spec for --recover: none | flaky (attempt 1 fails in fsync, attempt 2 in rename) | renameafter (rename works, error reported)."""
import datetime, errno, hashlib, json, os, runpy, subprocess, sys, time
from pathlib import Path

HERE = Path(__file__).resolve().parent
T = json.loads((HERE / 'reh_template.json').read_text())
EIO = lambda: OSError(errno.EIO, 'injected NAS error')

if sys.argv[1:2] and sys.argv[1] in ('--orig', '--recover'):
    mode, cfg, spec = sys.argv[1:4]
    n = dict(link=0, fsync=0, rename=0)
    link, fsync, rename, mkdir = os.link, os.fsync, os.rename, os.mkdir

    def link_(a, b, **k):
        n['link'] += 1
        if spec.startswith('link%d' % n['link']):
            if spec.endswith('after'):
                link(a, b, **k)
            raise EIO()
        return link(a, b, **k)

    def fsync_(fd):
        n['fsync'] += 1
        if spec == 'flaky' and n['fsync'] == 2:
            raise EIO()
        return fsync(fd)

    def rename_(a, b, **k):
        n['rename'] += 1
        if spec == 'renameafter' and n['rename'] == 1:
            rename(a, b, **k); raise EIO()
        if spec == 'flaky' and n['rename'] == 1:
            raise EIO()
        return rename(a, b, **k)

    def mkdir_(p, *a, **k):
        if spec == 'mkdir':
            raise EIO()
        return mkdir(p, *a, **k)
    os.link, os.fsync, os.rename, os.mkdir = link_, fsync_, rename_, mkdir_
    try:
        import pathlib
        pathlib._normal_accessor.mkdir = mkdir_  # Path.mkdir on Python 3.10
    except AttributeError:
        pass
    target = T['original_script']['path'] if mode == '--orig' else str(HERE / 'recover118_08.py')
    sys.argv = [target, cfg]
    runpy.run_path(target, run_name='__main__')
    raise SystemExit('no exit')

L, NAS = HERE / 'cases', Path(T['nas_rehearsal_root'])
L.mkdir(); os.mkdir(NAS)
ok = []


def sha(b):
    return hashlib.sha256(b).hexdigest()


def tree(p):
    return {str(x.relative_to(p)): (x.stat().st_size, sha(x.read_bytes())) if x.is_file() else 'dir' for x in sorted(Path(p).rglob('*'))} if Path(p).exists() else None


def setup(tag):
    d, ns = L / tag, NAS / tag
    d.mkdir(); ns.mkdir()
    w = os.urandom(T['real_weight_bytes'] if tag in ('P2', 'P4') else 65536)
    (d / 'last.pt').write_bytes(w)
    (d / 'formal_20261008.complete.json').write_text(json.dumps(dict(exit_code=0, epoch=30, adam_max_step=727320, run=T['expected']['run'],
                                                                     checkpoint_sha256=sha(w), bytes=len(w), standin=True)))
    base = dict(expected=T['expected'], source_weight=str(d / 'last.pt'), source_receipt=str(d / 'formal_20261008.complete.json'))
    (d / 'orig.json').write_text(json.dumps(dict(base, name=tag, log=str(d / 'orig.log'), handoff_dir=str(ns / 'orig'), bad_retries=3,
                                                 train_pids=[os.getpid()], interval_s=1, cap_after_s=12)))
    (d / 'rec.json').write_text(json.dumps(dict(base, log=str(d / 'rec.log'), original_script=T['original_script'], original_log=str(d / 'orig.log'),
                                                original_handoff_dir=str(ns / 'orig'), final_dir=str(ns / 'final'), retry_s=1,
                                                cap=(datetime.datetime.now().astimezone() + datetime.timedelta(seconds=120)).isoformat())))
    return d, ns


def run(mode, cfg, spec):
    return subprocess.run([sys.executable, '-B', __file__, mode, str(cfg), spec], stdin=subprocess.DEVNULL, timeout=300).returncode


def check(name, good, detail=''):
    ok.append(bool(good)); print('PASS' if good else 'FAIL', name, detail, flush=True)


def recover_case(tag, ospec, rspec, want, must, left='absent', before_recover=None, final=False):
    d, ns = setup(tag)
    rc = run('--orig', d / 'orig.json', ospec)
    last = (d / 'orig.log').read_text().strip().splitlines()[-1]
    if before_recover:
        before_recover(d, ns)
    t0 = tree(ns)
    if True:
        left_now = 'absent' if t0.get('orig') is None else sorted(k[5:] for k in t0 if k.startswith('orig/'))
        check('%s stand-in original: exit 1, %s left on the NAS' % (tag, left), rc == 1 and last.endswith(' EXIT 1 ERROR') and left_now == left, str(left_now))
    rr = run('--recover', d / 'rec.json', rspec)
    log = (d / 'rec.log').read_text(); t1 = tree(ns)
    kept = all(t1.get(k) == v for k, v in t0.items())
    fin = {k[6:]: v for k, v in t1.items() if k.startswith('final/')}
    src = [(d / x).stat().st_size for x in ('last.pt', 'formal_20261008.complete.json')]
    good_final = sorted(fin) == ['formal_20261008.complete.json', 'handoff.json', 'last.pt'] and fin['last.pt'] == (src[0], sha((d / 'last.pt').read_bytes())) \
        and fin['formal_20261008.complete.json'] == (src[1], sha((d / 'formal_20261008.complete.json').read_bytes()))
    nothing = t1 == t0
    check('%s recovery exit %s (expected %s), %s, earlier NAS files all kept' % (tag, rr, want, 'complete new folder' if final else 'nothing written'),
          rr == want and all(m in log for m in must) and kept and (good_final if final else nothing), '| ' + log.strip().splitlines()[-1][:170])
    if not ok[-1]:
        print(log[-2500:])
    return d, ns, t1


R, W = 'formal_20261008.complete.json', 'last.pt'
recover_case('P0', 'mkdir', 'none', 0, ['EXIT 0 RECOVERED'], final=True)
recover_case('P1', 'link1', 'none', 0, ['EXIT 0 RECOVERED'], left=[], final=True)
recover_case('P2', 'link2', 'none', 0, ['EXIT 0 RECOVERED'], left=[W], final=True)
recover_case('P3', 'link3', 'none', 0, ['EXIT 0 RECOVERED'], left=[R, W], final=True)
_, _, t = recover_case('P4', 'link2', 'flaky', 0, ['NAS_ERROR', 'ATTEMPT 3 ', 'EXIT 0 RECOVERED'], left=[W], final=True)
check('P4 the two failed attempts are still there', 'final.attempt_01' in t and 'final.attempt_02' in t and 'final.attempt_03' not in t)
recover_case('P5', 'link2', 'renameafter', 0, ['NAS_ERROR', 'EXIT 0 RECOVERED'], left=[W], final=True)
recover_case('N1', 'link3after', 'none', 9, ['EXIT 9 ORIGINAL_USABLE'], left=sorted(['handoff.json', R, W]))


def one_char(d, ns):
    p = d / R; j = json.loads(p.read_text()); c = j['checkpoint_sha256']
    j['checkpoint_sha256'] = ('0' if c[0] != '0' else '1') + c[1:]; p.write_text(json.dumps(j))


recover_case('N3', 'link2', 'none', 3, ['EXIT 3 RECEIPT_BAD', 'checkpoint_sha256 equals weight digest'], left=[W], before_recover=one_char)
recover_case('N4', 'link2', 'none', 7, ['EXIT 7 FINAL_EXISTS'], left=[W], before_recover=lambda d, ns: (ns / 'final').mkdir())

# N2: the original still waits (no receipt yet), then ends by its cap: the recovery must refuse both times
d, ns = setup('N2')
cfg = json.loads((d / 'orig.json').read_text()); cfg['source_receipt'] = str(d / 'not_yet.json'); (d / 'orig.json').write_text(json.dumps(cfg))
p = subprocess.Popen([sys.executable, '-B', T['original_script']['path'], str(d / 'orig.json')], stdin=subprocess.DEVNULL)
time.sleep(3)
t0 = tree(ns); rr = run('--recover', d / 'rec.json', 'none'); log = (d / 'rec.log').read_text()
check('N2a original still waiting: recovery exit %s (expected 8), nothing written' % rr, rr == 8 and 'WAIT receipt absent' in log and tree(ns) == t0, '| ' + log.strip().splitlines()[-1][:150])
rc = p.wait(timeout=60)
c2 = dict(json.loads((d / 'rec.json').read_text()), log=str(d / 'rec2.log')); (d / 'rec2.json').write_text(json.dumps(c2))
rr = run('--recover', d / 'rec2.json', 'none'); log = (d / 'rec2.log').read_text()
check('N2b original ended by its cap (exit %s): recovery exit %s (expected 8), nothing written' % (rc, rr), rc == 6 and rr == 8 and 'EXIT 6 CAP' in log and tree(ns) == t0)
real = [x for x in Path(T['nas_real_parent']).iterdir() if x.name.startswith(T['real_final_name'])]
check('X1 no real recovery folder on the NAS', not real, str(real))
print('RESULT', 'PASS' if all(ok) else 'FAIL', len(ok), 'checks')
sys.exit(0 if all(ok) else 1)
