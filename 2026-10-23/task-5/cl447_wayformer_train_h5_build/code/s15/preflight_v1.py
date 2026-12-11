#!/usr/bin/env python3
"""CL447 supplement 15 step 2 and the conditions of both approved scripts, checked before anything is sent.

  P1 both scripts' SHA-256, recomputed, equal the dispatch's (and the gate record names the same 8-hex prefixes)
  P2 the wrapper copy's own rules accept both scripts; the original's still refuse them (nothing is run or sent)
  P3 fresh read-only listings: identity, listing SHA, acceptance PASS, no foreign file, link, mount or user, as the
     scripts' own guards will require; the listing command is the same text in the script and in the listing script
argv: <dispatch> <gate> <original wrapper> <copy> <rehearsal script> <its listing record> <probe script> <its listing record>
"""
import hashlib
import importlib.util
import os
import re
import sys

sys.dont_write_bytecode = True
a = sys.argv[1:]
dispatch, gate, orig, copy_ = a[:4]
pairs = [(a[4], a[5]), (a[6], a[7])]
bad = 0


def check(name, ok, info=''):
    global bad
    bad += not ok
    print('%-62s %s %s' % (name, 'OK' if ok else 'STOP', info))


def load(path, name):
    spec = importlib.util.spec_from_file_location(name, path)
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    return m


def accepted(m, text):
    if m.DENY.search(text):
        return False
    return all(any(t.startswith(p) for p in m.ALLOWED_RM)
               for x in m.RM.findall(text) for t in x.split()[1:] if not t.startswith('-'))


d, g = open(dispatch, encoding='utf-8').read(), open(gate, encoding='utf-8').read()
mo, mc = load(orig, 'wo'), load(copy_, 'wc')
for script, record in pairs:
    n = os.path.basename(script)
    raw = open(script, 'rb').read()
    h = hashlib.sha256(raw).hexdigest()
    m = re.search(re.escape(n) + r'`[：:]\s*`([0-9a-f]{64})`', d)
    check('P1 SHA = dispatch: ' + n, m and m.group(1) == h, h)
    check('P1 prefix in gate record: ' + n, '`%s…`' % h[:8] in g)
    t = raw.decode()
    check('P2 copy accepts: ' + n, accepted(mc, t))
    check('P2 original refuses: ' + n, not accepted(mo, t))
    target = re.search(r'^Q=(\S+)$', t, re.M).group(1)
    ident = re.search(r'= "thsxw (\d+) (\d+)"', t)
    want = re.search(r'= "([0-9a-f]{64})" \]', t).group(1)
    removing = [l for l in t.split('\n') if re.match(r'^\s*r[m]\s', l)]
    check('P3 one literal removing line: ' + n, len(removing) == 1 and removing[0].split()[-1] == target, target)
    r = open(record, encoding='utf-8', errors='replace').read().replace('\r', '')
    check('P3 identity now: ' + n, 'target: directory thsxw inode=%s dev=%s %s\n' % (ident.group(1), ident.group(2), target) in r)
    check('P3 real path now: ' + n, 'realpath=%s\n' % target in r)
    check('P3 listing SHA now: ' + n, 'listing_sha=%s\n' % want in r, want)
    check('P3 acceptance PASS now: ' + n, 'acceptance_state=PASS\n' in r)
    check('P3 no foreign file, link, mount: ' + n, bool(re.search(r'^not_ours=0 symlinks=0 multilinked=0 mounts=0$', r, re.M)))
    check('P3 not in use: ' + n, 'scan_done\n' in r and 'uses:' not in r)
    cmd = lambda s: re.search(r'^L=\$\(find .*$', s, re.M).group(0)
    ls = 's14_l2_rehearsal_listing.sh' if 'rehearsal' in n else 's14_l1_probe_listing.sh'
    check('P3 same listing command: ' + n,
          cmd(t) == cmd(open(os.path.join(os.path.dirname(script), ls), encoding='utf-8').read()))
print('PREFLIGHT', 'STOP' if bad else 'CHECKS_PASS')
sys.exit(1 if bad else 0)
