"""CL417 supplement 07: complete the restart inputs mx_r2 / my_r2 (idempotent; resumes a build cut off by an SSH timeout at 01:32).
Each <arm>_r2/inputs = the sealed filtered lists and frozen H manifest copied from <arm>/inputs (checked against SEAL_<arm>_inputs.sha256),
plus 20 links 0.h5 -> /mnt/evo/thsxw/cl417_exposure/h5_trainorder/<root>/0.h5.  Read-only afterwards."""
import hashlib, json, os, shutil, stat, sys
H = '/home/thsxw/cl417_exposure'; E = '/mnt/evo/thsxw/cl417_exposure/h5_trainorder'
def sha(p): return hashlib.sha256(open(p, 'rb').read()).hexdigest()
out = {}
for a in ('mx', 'my'):
    src, dst = H + '/' + a + '/inputs', H + '/' + a + '_r2/inputs'
    seal = dict((l.split()[1][2:] if l.split()[1].startswith('./') else l.split()[1], l.split()[0]) for l in open(H + '/ctl/SEAL_%s_inputs.sha256' % a))
    for rel, want in sorted(seal.items()):
        p = os.path.join(dst, rel)
        os.makedirs(os.path.dirname(p), exist_ok=True)
        if not (os.path.isfile(p) and sha(p) == want):
            if os.path.exists(p):
                os.chmod(p, 0o644)
            shutil.copy2(os.path.join(src, rel), p)
        if sha(p) != want:
            sys.exit('STOP: %s %s does not match the seal' % (a, rel))
    for r in sorted(os.listdir(dst + '/data/h5_trainorder')):
        l = os.path.join(dst, 'data/h5_trainorder', r, '0.h5')
        t = os.path.join(E, r, '0.h5')
        if os.path.islink(l) and os.readlink(l) != t:
            sys.exit('STOP: wrong link %s' % l)
        if not os.path.lexists(l):
            os.symlink(t, l)
    for d, dirs, files in os.walk(dst):
        for n in files:
            p = os.path.join(d, n)
            if not os.path.islink(p):
                os.chmod(p, 0o444)
    for d, dirs, files in os.walk(dst, topdown=False):
        os.chmod(d, 0o555)
    links = [os.path.join(d, n) for d, _, fs in os.walk(dst) for n in fs if os.path.islink(os.path.join(d, n))]
    out[a] = {'files_sealed_ok': len(seal), 'links': len(links), 'links_to_evo': sum(os.readlink(x).startswith(E + '/') for x in links)}
json.dump(out, open(H + '/ctl/inputs_r2.json', 'w'), indent=1, sort_keys=True)
print(json.dumps(out))
