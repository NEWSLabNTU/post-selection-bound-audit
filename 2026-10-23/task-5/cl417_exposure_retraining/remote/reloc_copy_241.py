"""CL417 supplement 07 on 241 (user ruling 2026-11-21 01:2x: free evo, restart M_X).

Phase A: relocate ONE WOMD training-side directory SRC from evo to /home/thsxw/cl417_evo_relocated/<same relative path>:
  hash every source file -> rsync -a -> hash the copy and the source again -> all three equal (sha256 + size, same file set)
  -> no process of this account has a file under SRC open -> rename SRC aside, symlink SRC -> copy (old path keeps working)
  -> remove the renamed source.  Any mismatch or open file: stop, remove nothing.
Phase B: copy the 8 roots that sit on /home onto evo (/mnt/evo/thsxw/cl417_exposure/h5_trainorder/<root>/), each 0.h5 and file_list.pkl
  checked against the formal root table SHA, read-only afterwards; before each root evo must keep >= 50 GB free after it.
Ledger in CTL: reloc.log (JSON lines), reloc_manifest.json, reloc_ledger.json, copy.done / *.failed.

  python3 -B -I reloc_copy_241.py CTL SRC ROOTS_JSON"""
import hashlib, json, os, shutil, subprocess, sys, time

CTL, SRC, ROOTS = sys.argv[1], sys.argv[2], json.loads(open(sys.argv[3]).read())
EVO_PREFIX = '/mnt/evo/thsxw/'
DST = '/home/thsxw/cl417_evo_relocated/' + SRC[len(EVO_PREFIX):]
ASIDE = SRC + '.cl417_removing'
HOME_ROOTS = '/home/thsxw/cl417_exposure/h5_trainorder_home'
EVO_ROOTS = '/mnt/evo/thsxw/cl417_exposure/h5_trainorder'
MARGIN = 50 * 10**9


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
        for n in sorted(files):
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
    if not SRC.startswith(EVO_PREFIX + 'womd_train/') or os.path.islink(SRC) or not os.path.isdir(SRC):
        fail('SRC must be a plain directory under /mnt/evo/thsxw/womd_train/')
    if os.path.lexists(DST) or os.path.lexists(ASIDE):
        fail('destination or aside path exists')
    if open_under(SRC):
        fail('files under SRC are open', hits=open_under(SRC)[:5])
    t0 = time.time()
    before = tree(SRC)
    nbytes = sum(v[1] for v in before.values() if v[0] != 'link')
    log(event='source_hashed', files=len(before), bytes=nbytes, s=round(time.time() - t0))
    os.makedirs(os.path.dirname(DST))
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


def phase_b():
    for rid, art, fl, size in ROOTS:
        src, dst = os.path.join(HOME_ROOTS, rid), os.path.join(EVO_ROOTS, rid)
        if not os.path.isdir(src):
            continue  # this root was pulled to evo directly
        if os.path.exists(os.path.join(CTL, 'evo_ok_' + rid)):
            continue
        free = shutil.disk_usage('/mnt/evo').free
        if free - size - (64 << 20) < MARGIN:
            fail('no room on evo for %s' % rid, free=free)
        os.makedirs(dst)
        t0 = time.time()
        r = subprocess.run(['rsync', '-a', src + '/0.h5', src + '/file_list.pkl', dst + '/'], capture_output=True, text=True, stdin=subprocess.DEVNULL)
        h5, fls = sha(os.path.join(dst, '0.h5')), sha(os.path.join(dst, 'file_list.pkl'))
        ok = r.returncode == 0 and h5 == art and fls == fl and os.path.getsize(os.path.join(dst, '0.h5')) == size
        log(event='root_copied', root=rid, rc=r.returncode, h5_sha_ok=h5 == art, file_list_sha_ok=fls == fl, s=round(time.time() - t0))
        if not ok:
            fail('root %s copy or SHA' % rid)
        for n in ('0.h5', 'file_list.pkl'):
            os.chmod(os.path.join(dst, n), 0o444)
        open(os.path.join(CTL, 'evo_ok_' + rid), 'w').write(h5 + '\n')
    log(event='all_roots_on_evo')
    open(os.path.join(CTL, 'copy.done'), 'w').write('ok\n')


if __name__ == '__main__':
    log(event='start', src=SRC, dst=DST, pid=os.getpid())
    phase_a()
    phase_b()
