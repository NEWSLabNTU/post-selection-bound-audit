"""CL1017-12: derive scripts_r2/launch08_04.sh from launch08_03.sh and tools/wait08_r3.py from wait08_r2.py
(refuses to overwrite), and record both diffs. Usage: <python> -B make_s08_r4.py <diff record (new)>
Only the card condition changes (SUPPLEMENT_CL1017_12 section 1): processes of this account (MTR, thsxw) and of unreadable
owner no longer block the launch; free GPU memory >= THRESHOLD_FREE_MIB (3,732 MiB, unchanged) is the card condition.
Such processes are still recorded (launch.json corun.own_or_unknown; the waiter logs the raw poll). Nothing else changes.
"""
import difflib, hashlib, sys
from pathlib import Path

D = Path(__file__).resolve().parents[1]
JOBS = [
    ('scripts_r2/launch08_03.sh', 'c67ceed187ad0af3e29c939eaf192fc038ae77c3ece082717d76680c2b9860d1', 'scripts_r2/launch08_04.sh', [
        ("# of this account (or of unreadable owner) on the card and free GPU memory >= THRESHOLD_FREE_MIB. make_s08_scripts_r3.py.\n",
         "# of this account (or of unreadable owner) on the card and free GPU memory >= THRESHOLD_FREE_MIB. make_s08_scripts_r3.py.\n"
         "# r4 (CL1017-12), supersedes launch08_03.sh: processes of this account (MTR) and of unreadable owner no longer block; they\n"
         "# are recorded in launch.json as corun.own_or_unknown. The card condition is free GPU memory >= THRESHOLD_FREE_MIB. make_s08_r4.py.\n"),
        ("me = os.getuid(); cotenants = []; blocked = []\n", "me = os.getuid(); cotenants = []; own_or_unknown = []\n"),
        ("    (blocked if a_uid is None or a_uid == me else cotenants)", "    (own_or_unknown if a_uid is None or a_uid == me else cotenants)"),
        ("corun = dict(cotenants=cotenants, blocked=blocked,", "corun = dict(cotenants=cotenants, own_or_unknown=own_or_unknown,"),
        ("    assert not blocked, ('a process of this account or of unreadable owner is on the card, not launched', blocked)\n", ""),
    ]),
    ('tools/wait08_r2.py', 'd67d14b12ca7e3aaf86d619525700971021d73610f1bf8fd9f79a826fbc99518', 'tools/wait08_r3.py', [
        ("the DenseTNT 08 ledger, r2 (CL1017-11). Supersedes wait08.py.\n",
         "the DenseTNT 08 ledger, r3 (CL1017-12). Supersedes wait08_r2.py.\n"
         "r3: processes of this account (MTR) and of unreadable owner no longer block (SUPPLEMENT_CL1017_12 section 1); the raw\n"
         "poll, which lists them, is still logged. Made by make_s08_r4.py from wait08_r2.py; nothing else changed.\n"),
        ("Usage: <python> -B wait08_r2.py <log name", "Usage: <python> -B wait08_r3.py <log name"),
        ("and on 133: no compute process owned by this\n                     account (uid = SELF_UID) or of unreadable owner (UNKNOWN), and FREE_MIB >= THRESHOLD_FREE_MIB\n",
         "and on 133 FREE_MIB >= THRESHOLD_FREE_MIB\n                     (r3: this account's and unreadable-owner processes on the card do not block)\n"),
        ("        elif m.group(2) == 'UNKNOWN':\n            reasons.append('owner unreadable: pid ' + m.group(1))\n"
         "        elif m.group(2) == self_uid.group(1):\n            reasons.append('this account on the card: pid ' + m.group(1))\n",
         "        elif m.group(2) in ('UNKNOWN', self_uid.group(1)):\n"
         "            pass  # r3 (CL1017-12): this account's (MTR) and unreadable-owner processes no longer block; logged raw\n"),
        ("put(f'WAIT08_R2_START ", "put(f'WAIT08_R3_START "),
    ]),
]
diffs = []
for src, sha, dst, subs in JOBS:
    raw = (D / src).read_bytes()
    assert hashlib.sha256(raw).hexdigest() == sha, src
    old = raw.decode('utf-8'); text = old
    for o, n in subs:
        assert text.count(o) == 1, (src, o[:70])
        text = text.replace(o, n)
    with open(D / dst, 'x', encoding='utf-8', newline='\n') as f:
        f.write(text)
    diffs.append(''.join(difflib.unified_diff(old.splitlines(keepends=True), text.splitlines(keepends=True),
                                              fromfile=src, tofile=dst, n=0)))
    print(hashlib.sha256(text.encode('utf-8')).hexdigest(), dst)
with open(sys.argv[1], 'x', encoding='utf-8', newline='\n') as f:
    f.write(''.join(diffs))
