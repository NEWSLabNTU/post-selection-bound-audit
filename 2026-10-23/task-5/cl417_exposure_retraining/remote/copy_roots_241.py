"""CL417 supplement 07, phase B only (re-run 2026-11-21 17:5x): phase A finished at 13:18 (ledger 7ababd78...), phase B then stopped on
PermissionError because the evo h5_trainorder folder had been made read-only when the inputs were sealed.  This run makes that one folder
owner-writable, copies the 8 /home roots exactly as phase B of reloc_copy_241.py (8...), then makes the folder read-only again.

  python3 -B -I copy_roots_241.py CTL ROOTS_JSON
Supplement 08: every uncaught error writes copy.failed; a half-built root (no evo_ok marker) is cleared of this task's files and recopied."""
import hashlib, json, os, re, shutil, signal, subprocess, sys, time

CTL, ROOTS = sys.argv[1], json.loads(open(sys.argv[2]).read())
HOME_ROOTS = '/home/thsxw/cl417_exposure/h5_trainorder_home'
EVO_ROOTS = '/mnt/evo/thsxw/cl417_exposure/h5_trainorder'
MARGIN = 50 * 10**9


def log(**kw):
    kw['t'] = time.strftime('%Y-%m-%dT%H:%M:%S%z')
    with open(os.path.join(CTL, 'reloc.log'), 'a') as f:
        f.write(json.dumps(kw, sort_keys=True) + '\n')


def fail(msg, **kw):
    log(event='failed', reason=msg, **kw)
    open(os.path.join(CTL, 'copy.failed'), 'w').write(msg + '\n')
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
        if os.path.isdir(dst):  # supplement 08: a root left half-built (no evo_ok marker): remove only the files this task writes there
            os.chmod(dst, 0o755)  # an earlier run's final step may have made it read-only
            for n in os.listdir(dst):
                if n not in ('0.h5', 'file_list.pkl') and not re.match(r'^\.(0\.h5|file_list\.pkl)\.[A-Za-z0-9]{6}$', n):  # rsync's own temp file
                    fail('unexpected file %s in %s' % (n, dst))
                os.chmod(os.path.join(dst, n), 0o644)
                os.remove(os.path.join(dst, n))
            log(event='partial_root_cleared', root=rid)
        os.makedirs(dst, exist_ok=True)
        t0 = time.time()
        global CHILD
        CHILD = subprocess.Popen(['rsync', '-a', src + '/0.h5', src + '/file_list.pkl', dst + '/'], stdout=subprocess.PIPE, stderr=subprocess.PIPE, stdin=subprocess.DEVNULL, text=True)
        out, err = CHILD.communicate()
        r = subprocess.CompletedProcess(CHILD.args, CHILD.returncode, out, err)
        CHILD = None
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


CHILD = None


def on_term(signum, frame):  # supplement 08 follow-up: a stopped job takes its rsync child with it (17:57 left an orphan)
    if CHILD is not None and CHILD.poll() is None:
        CHILD.terminate()
        CHILD.wait(timeout=60)
    raise RuntimeError('terminated by signal %d' % signum)


if __name__ == '__main__':
    signal.signal(signal.SIGTERM, on_term)
    log(event='phase_b_rerun_start', pid=os.getpid())
    os.chmod(EVO_ROOTS, 0o755)
    try:
        phase_b()
    except SystemExit:
        raise
    except BaseException as exc:  # supplement 08: every uncaught error leaves copy.failed (class only)
        log(event='failed', reason='uncaught %s' % type(exc).__name__)
        open(os.path.join(CTL, 'copy.failed'), 'w').write('uncaught %s' % type(exc).__name__ + chr(10))
        raise
    finally:
        for r in os.listdir(EVO_ROOTS):
            os.chmod(os.path.join(EVO_ROOTS, r), 0o555)
        os.chmod(EVO_ROOTS, 0o555)
