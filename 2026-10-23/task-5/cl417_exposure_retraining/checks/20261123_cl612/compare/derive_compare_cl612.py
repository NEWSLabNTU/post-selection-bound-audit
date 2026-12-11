"""CL612 section 3.4 and SUPPLEMENT_01 items 1, 5, 6: the label-free comparison builders, derived from the CL587 builder r2
(checks/20261123_cl587/build_replication_cl587_r2.py, 8695ffa5..., accepted by CL589) by exact text changes, each printed as a diff:

  build_v3v2_cl612.py      v3 against v2: E1-E4 (seeded, dataset and shuffle events; step and exposure rows over the common length) and
                           E5 (every epoch with a complete checkpoint on both sides).  Changes: (1) the run table (v3 grows, v2 is finished);
                           (2) every checkpoint compared is first hashed and checked against its lineage row's checkpoint_sha256, printed
                           observed beside expected (B_CK_SHA); a mismatch skips that epoch's load and is judged a failure.
  build_smoke_cl612.py     M_Y's start checks b2/b3 (unrevised entry) against M_Y's formal run (the revision): E1-E4 over the start check's
                           complete rows (E5 is NONE: a start check publishes no checkpoint).  Change: the run table only.

The copied deep_compare and everything else stay as CL587 r2 has them.  Writes two new files; prints the diffs.

usage: python -I -B derive_compare_cl612.py OUT_DIR"""
import difflib, hashlib, os, sys

SRC = 'D:/Codex/2026-10-23/task-5/cl417_exposure_retraining/checks/20261123_cl587/build_replication_cl587_r2.py'
SRC_SHA = '8695ffa5cbbdc0e81fc54a4e0db2b95e03300e82ccc6dc0fa3913a3c817519bc'
TABLE = ("RUNS = (('v1', H + '/mx/runtime', 'cl417-mx-s20261007-v1'),\n"
         "        ('b1', H + '/smoke/mx_b1/runtime', 'cl417-mx-smokeb1-s20261007-v1'),\n"
         "        ('v2', H + '/mx_r2/runtime', 'cl417-mx-s20261007-v2'))\n"
         "PAIRS = (('v1', 'v2'), ('b1', 'v2'))\n"
         "GROWING = ('v2',)\n")
CK_STORE = "                    ck.setdefault(r.get('epoch'), []).append(p)\n"
CK_LOAD = "        pa, pb = ca[e][0], cb[e][0]\n"
CK_COMMON = "    common = sorted(e for e in set(ca) & set(cb) if len(ca[e]) == 1 and len(cb[e]) == 1 and os.path.isfile(ca[e][0]) and os.path.isfile(cb[e][0]))\n"
HEADER_NOTE = '# CL587 (CL417, design 5.3): read-only, bit-exact comparison of M_X\'s launches on 241.  Built by build_replication_cl587.py; sent once by send_one.py.\n'
CHANGES = {
    'v3v2': [
        (TABLE, "RUNS = (('v3', H + '/mx_r3/runtime', 'cl417-mx-s20261007-v3'),\n"
                "        ('v2', H + '/mx_r2/runtime', 'cl417-mx-s20261007-v2'))\n"
                "PAIRS = (('v3', 'v2'),)\n"
                "GROWING = ('v3',)\n"),
        (CK_STORE, "                    ck.setdefault(r.get('epoch'), []).append(p)\n"
                   "                    CK_RECORDED[p] = r.get('checkpoint_sha256')  # CL612: the lineage row's digest of this file\n"),
        (CK_COMMON, CK_COMMON.replace("os.path.isfile(cb[e][0]))", "os.path.isfile(cb[e][0]) and ck_sha_ok(pair, e, ca[e][0], cb[e][0]))")),
        (HEADER_NOTE, '# CL612 (CL417): read-only, bit-exact comparison of v3 with v2 on 241.  Built by build_v3v2_cl612.py (derived from CL587 r2).\n'),
    ],
    'smoke': [
        (TABLE, "RUNS = (('b2', H + '/smoke/my_r3_b2/runtime', 'cl417-my-smokeb2-s20261007-v3'),\n"
                "        ('b3', H + '/smoke/my_r3_b3/runtime', 'cl417-my-smokeb3-s20261007-v3'),\n"
                "        ('my', H + '/my_r3/runtime', 'cl417-my-s20261007-v3'))\n"
                "PAIRS = (('b2', 'my'), ('b3', 'my'))\n"
                "GROWING = ('my',)\n"),
        (HEADER_NOTE, '# CL612 (CL417): read-only comparison of M_Y\'s start checks with M_Y\'s formal run on 241.  Built by build_smoke_cl612.py (derived from CL587 r2).\n'),
    ],
}
SHA_HELPER_ANCHOR = "def pick(tag):\n"
SHA_HELPER = ('CK_RECORDED = {}\n\n\n'
              'def ck_sha_ok(pair, e, pa, pb):\n'
              '    """CL612: hash both files and compare with their lineage rows before anything is loaded."""\n'
              '    ok = True\n'
              '    for side, p in (("a", pa), ("b", pb)):\n'
              '        h = hashlib.sha256()\n'
              '        with open(p, "rb") as f:\n'
              '            for block in iter(lambda: f.read(1 << 24), b""):\n'
              '                h.update(block)\n'
              '        got, want = h.hexdigest(), CK_RECORDED.get(p)\n'
              '        say("B_CK_SHA", "E5", pair, "epoch %s" % e, side, p, "observed=%s" % got, "expected=%s" % want, "match" if got == want else "MISMATCH")\n'
              '        ok &= got == want\n'
              '    return ok\n\n\n')
OUT = {'v3v2': 'build_v3v2_cl612.py', 'smoke': 'build_smoke_cl612.py'}
out_dir = sys.argv[1]
src = open(SRC, 'rb').read()
if hashlib.sha256(src).hexdigest() != SRC_SHA:
    sys.exit('STOP: the CL587 builder r2 is not %s' % SRC_SHA)
text = src.decode('utf-8')
os.makedirs(out_dir)
for key, changes in CHANGES.items():
    new = text
    for old, rep in changes:
        if new.count(old) != 1:
            sys.exit('STOP: %s: an anchor occurs %d times: %r' % (key, new.count(old), old[:80]))
        new = new.replace(old, rep)
    if key == 'v3v2':
        if new.count(SHA_HELPER_ANCHOR) != 1:
            sys.exit('STOP: helper anchor')
        new = new.replace(SHA_HELPER_ANCHOR, SHA_HELPER + SHA_HELPER_ANCHOR)
    path = os.path.join(out_dir, OUT[key])
    with open(path, 'x', encoding='utf-8', newline='\n') as f:
        f.write(new)
    diff = list(difflib.unified_diff(text.split('\n'), new.split('\n'), 'build_replication_cl587_r2.py', OUT[key], n=0, lineterm=''))
    print('BUILDER %s sha256=%s changed_lines=%d' % (OUT[key], hashlib.sha256(new.encode('utf-8')).hexdigest(),
                                                     sum(1 for d in diff if d[:1] in '+-' and not d.startswith(('+++', '---')))))
    for d in diff:
        print('  ' + d)
