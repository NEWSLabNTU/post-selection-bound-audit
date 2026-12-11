"""Review candidate: copy, verify, preserve the old path, release SSD allocation. Not executed."""
import hashlib, json, os, shutil, subprocess, sys, time

CTL, SRC = sys.argv[1], sys.argv[2]
EVO_PREFIX = '/mnt/evo/thsxw/'
DST = '/home/thsxw/cl829_evo_relocated_20261202/' + SRC[len(EVO_PREFIX):]
ASIDE = SRC + '.cl829_moving_20261202'


def log(**kw):
    kw['t'] = time.strftime('%Y-%m-%dT%H:%M:%S%z')
    with open(os.path.join(CTL, 'reloc.log'), 'a') as f:
        f.write(json.dumps(kw, sort_keys=True) + '\n')


def fail(msg, **kw):
    log(event='failed', reason=msg, **kw)
    open(os.path.join(CTL, 'reloc.failed'), 'w').write(msg + '\n')
    sys.exit(3)


def sha(p):
    h = hashlib.sha256()
    with open(p, 'rb') as f:
        for b in iter(lambda: f.read(1 << 24), b''):
            h.update(b)
    return h.hexdigest()


def tree(root):
    out = {}
    for d, dirs, files in os.walk(root):
        dirs.sort()
        for n in sorted(files + [n for n in dirs if os.path.islink(os.path.join(d, n))]):
            p = os.path.join(d, n)
            out[os.path.relpath(p, root)] = ('link', os.readlink(p)) if os.path.islink(p) else (sha(p), os.path.getsize(p))
    return out


def open_under(prefix):
    hits = []
    for pid in os.listdir('/proc'):
        if pid.isdigit():
            try:
                for fd in os.listdir('/proc/%s/fd' % pid):
                    t = os.readlink('/proc/%s/fd/%s' % (pid, fd))
                    if t.startswith(prefix):
                        hits.append((pid, t))
            except OSError:
                pass
    return hits


def phase_a():
    if SRC not in ('/mnt/evo/thsxw/unitraj_av2_v1/data', '/mnt/evo/thsxw/womd_train') or os.path.realpath(SRC) != SRC or not os.path.isdir(SRC):
        fail('source is not one of the two exact reviewed directories')
    if os.path.lexists(DST) or os.path.lexists(ASIDE):
        fail('destination or aside path exists')
    if open_under(SRC):
        fail('files under SRC are open', hits=open_under(SRC)[:5])
    t0 = time.time()
    before = tree(SRC)
    nbytes = sum(v[1] for v in before.values() if v[0] != 'link')
    log(event='source_hashed', files=len(before), bytes=nbytes, s=round(time.time() - t0))
    os.makedirs(os.path.dirname(DST), exist_ok=True)
    r = subprocess.run(['rsync', '-a', SRC + '/', DST + '/'], capture_output=True, text=True, stdin=subprocess.DEVNULL)
    log(event='copied', rc=r.returncode, stderr=r.stderr[-1500:], s=round(time.time() - t0))
    if r.returncode != 0:
        fail('rsync rc %d' % r.returncode)
    dst, again = tree(DST), tree(SRC)
    bad = sorted(k for k in set(before) | set(dst) | set(again) if not (before.get(k) == dst.get(k) == again.get(k)))
    log(event='verified', files=len(dst), differing=len(bad), s=round(time.time() - t0))
    if bad:
        fail('%d files differ' % len(bad), first=bad[:10])
    if open_under(SRC):
        fail('files under SRC opened during the copy', hits=open_under(SRC)[:5])
    with open(os.path.join(CTL, 'reloc_manifest.json'), 'w') as f:
        json.dump(sorted([k] + list(v) for k, v in before.items()), f)
    os.rename(SRC, ASIDE)
    os.symlink(DST, SRC)
    listing = {k: v[1] for k, v in before.items() if v[0] != 'link'}
    seen = {os.path.relpath(os.path.join(d, n), SRC): os.path.getsize(os.path.join(d, n)) for d, _, fs in os.walk(SRC + '/') for n in fs}
    if os.path.realpath(SRC) != DST or seen != listing:
        os.unlink(SRC)
        os.rename(ASIDE, SRC)
        fail('link check failed; source restored')
    free0 = shutil.disk_usage('/mnt/evo').free
    shutil.rmtree(ASIDE)
    led = {'moved': SRC, 'to': DST, 'old_path': 'symlink -> ' + DST, 'files': len(before), 'bytes': nbytes,
           'sha_check': 'all %d files equal: source before, copy, source after' % len(before),
           'manifest_sha256': sha(os.path.join(CTL, 'reloc_manifest.json')),
           'evo_free_before_removal': free0, 'evo_free_after_removal': shutil.disk_usage('/mnt/evo').free, 'elapsed_s': round(time.time() - t0)}
    json.dump(led, open(os.path.join(CTL, 'reloc_ledger.json'), 'w'), indent=1, sort_keys=True)
    log(event='relocated', **led)


if __name__ == '__main__':
    log(event='start', src=SRC, dst=DST, pid=os.getpid())
    phase_a()
