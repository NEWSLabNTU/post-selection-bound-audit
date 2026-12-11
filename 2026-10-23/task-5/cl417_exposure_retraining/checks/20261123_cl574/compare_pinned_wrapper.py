"""CL574 section 4: compare the reviewer's ssh_log_pinned_cl574.py with the original ssh_log.py, line by line, and apply both wrappers'
own rules to the approved installer's text.  Prints raw facts only; the reading of the diff is written in the delivery.
Nothing is sent: main() of neither wrapper is called (both guard it with __name__ == '__main__'); the modules are loaded to read their
DENY, RM, ALLOWED_RM, HOSTS and PINNED values.

usage: python -I -B compare_pinned_wrapper.py"""
import difflib, hashlib, importlib.util, os, sys

ORIG = 'D:/Codex/2026-10-23/task-5/cl131_post_seed2_tools/phase_b/ssh_log.py'
PIN = 'D:/Codex/2026-10-23/task-5/cl574_cl417_my_prelaunch/ssh_log_pinned_cl574.py'
INST = 'D:/Codex/2026-10-23/task-5/cl417_exposure_retraining/package_my/install_watch4_241.sh'
WANT = {ORIG: 'a921bbcccfaa8e6647291d72f8651666ff7786c9a075389d73f832d0a3abe3a2',
        PIN: '6d906d7de759c012e25fe1f87e8008f6e7ce6d8e9dd4b1d4cf87905bfcf7b3cb',
        INST: 'cd256a0e750cc78e1fb0b34f6170e140481c28a9532ab236d8d9261aa953ad0d'}
sys.stdout.reconfigure(encoding='utf-8', newline='\n')
raw = {}
for p, h in WANT.items():
    with open(p, 'rb') as f:
        raw[p] = f.read()
    got = hashlib.sha256(raw[p]).hexdigest()
    print('SHA %s %s %s' % ('OK' if got == h else 'DIFFERS', got, p))
    if got != h:
        sys.exit(3)

print('== unified diff, original (a) against pinned (b), every line, no context limit')
a = raw[ORIG].decode('utf-8').splitlines()
b = raw[PIN].decode('utf-8').splitlines()
for ln in difflib.unified_diff(a, b, 'ssh_log.py', 'ssh_log_pinned_cl574.py', n=0, lineterm=''):
    print(ln)
sm = difflib.SequenceMatcher(None, a, b, autojunk=False)
same = sum(i2 - i1 for tag, i1, i2, j1, j2 in sm.get_opcodes() if tag == 'equal')
print('lines original=%d pinned=%d identical_lines_in_order=%d' % (len(a), len(b), same))
print('== opcodes (1-based line ranges)')
for tag, i1, i2, j1, j2 in sm.get_opcodes():
    if tag != 'equal':
        print('%s a:%d-%d b:%d-%d' % (tag, i1 + 1, i2, j1 + 1, j2))


def load(name, path):
    spec = importlib.util.spec_from_file_location(name, path)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


O = load('ssh_log_orig', ORIG)
P = load('ssh_log_pinned', PIN)
print('== module values')
for k in ('DENY', 'RM', 'ALLOWED_RM', 'HOSTS'):
    vo, vp = getattr(O, k), getattr(P, k)
    so = vo.pattern if hasattr(vo, 'pattern') else repr(sorted(vo) if isinstance(vo, set) else vo)
    sp = vp.pattern if hasattr(vp, 'pattern') else repr(sorted(vp) if isinstance(vp, set) else vp)
    print('%s %s original=%s pinned=%s' % (k, 'SAME' if so == sp else 'DIFFERENT', so, sp))
print('PINNED %r' % (P.PINNED,))
print('LOG original=%s pinned=%s same_folder=%s' % (O.LOG, P.LOG, os.path.samefile(str(O.LOG), str(P.LOG))))

print('== both wrappers\' rules on the installer text (as each main() computes it: bytes decoded utf-8 with replace)')
text = raw[INST].decode('utf-8', 'replace')
for tag, mod in (('original', O), ('pinned', P)):
    hits = []
    for no, line in enumerate(text.split('\n'), 1):
        for m in mod.DENY.finditer(line):
            hits.append('%d:%s' % (no, m.group(0)))
    rm_bad = [m for m in mod.RM.findall(text)
              if not all(any(t.startswith(p) for p in mod.ALLOWED_RM) for t in m.split()[1:] if not t.startswith('-'))]
    print('%s deny_hits=%s rm_matches=%d rm_outside_allowed=%d' % (tag, hits, len(mod.RM.findall(text)), len(rm_bad)))
print('installer_sha_in_PINNED=%s' % (hashlib.sha256(raw[INST]).hexdigest() in P.PINNED))
print('compare_end')
