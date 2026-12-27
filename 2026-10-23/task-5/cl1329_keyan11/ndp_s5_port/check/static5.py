"""PC only, research 11, 2026-12-22. Static and partial checks of the 241-side files of a package (entry5, bridge5,
outer5), on the PC: every file parses; bridge5 and entry5 import from the package; entry5.inventory5 accepts the
package and refuses it after one byte of one file changes; entry5.release accepts a test grant and refuses it after
one field changes; Domain5 keeps the unchanged bound()/independent_block()/verify() of bridge.Domain; outer5 and
entry5 never name the old scheduler.  The Linux-only parts (platform guard, CPU pin, Landlock, real inputs) are NOT
exercised here.  usage: static5.py <code root> <scratch folder (new)> <out json (new)>"""
import ast, hashlib, json, shutil, sys, time
from pathlib import Path
code, scratch, out = Path(sys.argv[1]).resolve(), Path(sys.argv[2]).resolve(), Path(sys.argv[3])
f = out.open('x', encoding='utf8')
sys.path[:0] = [str(code)]
checks = []


def chk(name, ok, seen=None):
    checks.append(dict(check=name, ok=bool(ok), seen=seen))


for name in ('lanes5.py', 'rec5.py', 'bridge5.py', 'entry5.py', 'outer5.py'):
    src = (code / name).read_text('utf8')
    ast.parse(src)
    words = [w for w in ('parent', 'admission', 'Admission', 'site_resources.Resources') if ('import ' + w) in src or ('from ' + w + ' ') in src]
    chk('%s parses, imports no old scheduler' % name, not words, words)
import entry5, bridge5, bridge, site_custody
chk('entry5 and bridge5 load from the package', Path(entry5.__file__).resolve().parent == code == Path(bridge5.__file__).resolve().parent)
for m in ('bound', 'independent_block', 'verify', 'verified_evidence', 'audited_inputs', 'bound_e9'):
    chk('Domain5.%s is the unchanged bridge.Domain one' % m, getattr(bridge5.Domain5, m) is getattr(bridge.Domain, m))
pkg = hashlib.sha256((code / 'FILES.json').read_bytes()).hexdigest()
m = entry5.inventory5(code, pkg)
chk('inventory5 accepts the package', len(m) > 90, len(m))
copy = scratch / 'code'
shutil.copytree(code, copy)
target = copy / 'retained107/independent5.py'
b = bytearray(target.read_bytes())
b[-2] ^= 1
target.write_bytes(bytes(b))
try:
    entry5.inventory5(copy, pkg)
    refused = False
except ValueError:
    refused = True
chk('inventory5 refuses one changed byte', refused)
root = scratch / 'cl1330_ndp_s5_E9-S5-125705-p01'
root.mkdir()
grant = dict(attempt='E9-S5-125705-p01', root=str(root), package_sha256=pkg, owner_sha256='0' * 64,
             lanes={'A': [1, 4, 5, 6, 7, 8, 9], 'B': [2, 10, 11, 12, 13, 14, 15], 'C': [3, 16, 17, 18, 19, 0]},
             cpus={'A': 20, 'B': 21, 'C': 22}, limit_s=230400, tail_s=7200, factor_permille=1250,
             end_ns=time.time_ns() + 4 * 86400 * 10 ** 9, worker_bytes=20 * 2 ** 30, eps=1e-6)
raw = site_custody.pack(grant)
(root / 'grant5.json').write_bytes(raw)
g, ctx = entry5.release(root, hashlib.sha256(raw).hexdigest())
chk('release accepts the test grant; context = grant digest', g == grant and ctx == hashlib.sha256(raw).hexdigest())
for k, v in (('limit_s', 230401), ('worker_bytes', 21 * 2 ** 30), ('attempt', 'E9-S5-125705-a01'), ('eps', 1e-5)):
    bad = dict(grant, **{k: v})
    r2 = scratch / ('bad_' + k) / ('cl1330_ndp_s5_' + bad['attempt'])   # folder name always matches, so only the field can refuse
    r2.mkdir(parents=True)
    rb = site_custody.pack(dict(bad, root=str(r2)))
    (r2 / 'grant5.json').write_bytes(rb)
    try:
        entry5.release(r2, hashlib.sha256(rb).hexdigest())
        refused = False
    except ValueError:
        refused = True
    chk('release refuses changed %s' % k, refused)
ok = all(c['ok'] for c in checks)
rec = dict(code=str(code), package=pkg, checks=checks, not_exercised=['site_entry.platform_guard', 'sched_setaffinity',
           'Bundle5 (Linux /proc, torch single thread)', 'isolate5 (Landlock)', 'Domain5.bound with the ten real inputs',
           'outer5 wait4 record'], result='PASS' if ok else 'FAIL')
f.write(json.dumps(rec, indent=1) + '\n')
f.close()
for c in checks:
    print('%-62s %s' % (c['check'], 'ok' if c['ok'] else 'WRONG'))
print('RESULT:', rec['result'])
sys.exit(0 if ok else 1)
