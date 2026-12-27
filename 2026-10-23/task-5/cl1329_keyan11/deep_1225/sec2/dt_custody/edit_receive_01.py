"""Adapt receive_sec2_dt.py (a byte copy of receive_deep_dt.py f070ac62) to the three DenseTNT files of note 7d7475b5.
Each replacement must match once; the file is written only when all match.  usage: python -I -B edit_receive_01.py"""
from pathlib import Path

p = Path(__file__).resolve().parent / 'receive_sec2_dt.py'
s = p.read_text(encoding='utf-8')
head_end = s.index('from pathlib import Path')
doc = '''"""PC custody for the DenseTNT part of note 7d7475b5 sections 2 and 3 (research 11, 2026-12-25), one fetch of three
files; copied from deep_1225/dt_custody/receive_deep_dt.py f070ac62; changed: three source files instead of two (SRCS,
NAMES, PREFIX, render, verify, usage), T (one folder deeper), ORDER, EVENT, the module key.
Order: coordinator 2026-12-25 evening (T5\\\\cl1329_keyan11\\\\ORDER_TONGCHOU_DEEPEN_FOLLOWUP_20261225.md: "数值只交主线总表
（二）").  Route as before: ssh command, owner-only ACL (owner_only.py 25a74dce), an exclusive new event folder as its
one-time lock, a numbered ssh_log record and index line, response checks, the accepted bytes put into the owner-only
event folder.
The request reads three files under /home/thsxw/cl1329_deep_1225/sec2 (each mode 600 in a 0700 folder):
dtb02/out/densetnt/prop_all.json and merge_densetnt.txt (deep_dt_b_02.py dfe7f157) and s3/out/densetnt/s3_sum_densetnt.txt
(deep_sec3_01.py 9984a9fc); checks each digest against the DT_FILE line of its run (passed by the caller, copied from the
run's own output) and returns all three base64 on one line after 'RESP ', separated by one space; the event folder is
deep_1225/sec2/dt_custody/DenseTNT-sec2-r1; the time limit is 300 s; the response check is: all decode, all have the
pinned digests, every line of each starts with a record of its part.  Nothing of the response is printed; the caller
sees digests, sizes, times and the hold word only.
usage: python -I -B cl1329_keyan11/deep_1225/sec2/dt_custody/receive_sec2_dt.py offline <prop> <merge> <s3sum>
       python -I -B cl1329_keyan11/deep_1225/sec2/dt_custody/receive_sec2_dt.py live <prop> <merge> <s3sum> <request>"""
'''
s = doc + s[head_end:]
rep = [
    ("T = HERE.parents[2]", "T = HERE.parents[3]"),
    ("ORDER = T / 'cl1329_keyan11/ORDER_TONGCHOU_ITEM2_RULER_ORDER_20261225.md'",
     "ORDER = T / 'cl1329_keyan11/ORDER_TONGCHOU_DEEPEN_FOLLOWUP_20261225.md'"),
    ("SRCS = ('/home/thsxw/cl1329_deep_1225/out/densetnt/rec.txt', "
     "'/home/thsxw/cl1329_deep_1225/out/densetnt/merge_densetnt.txt')",
     "SRCS = ('/home/thsxw/cl1329_deep_1225/sec2/dtb02/out/densetnt/prop_all.json',\n"
     "        '/home/thsxw/cl1329_deep_1225/sec2/dtb02/out/densetnt/merge_densetnt.txt',\n"
     "        '/home/thsxw/cl1329_deep_1225/sec2/s3/out/densetnt/s3_sum_densetnt.txt')"),
    ("NAMES = ('rec.txt', 'merge_densetnt.txt')",
     "NAMES = ('prop_all.json', 'merge_densetnt.txt', 's3_sum_densetnt.txt')"),
    ("PREFIX = (('A_SUPPORT DenseTNT ', 'A_MEAN DenseTNT ', 'D_COL DenseTNT ', 'D_MIN DenseTNT '),\n",
     "PREFIX = (('{',),\n"),
    ("           'C_WINDOWS DenseTNT ', 'C_COMMON DenseTNT ', 'C_PAIR DenseTNT ', 'C_AVG DenseTNT '))",
     "           'C_WINDOWS DenseTNT ', 'C_COMMON DenseTNT ', 'C_PAIR DenseTNT ', 'C_AVG DenseTNT '),\n"
     "          ('S3 DenseTNT ',))"),
    ("EVENT = HERE / 'DenseTNT-deep-r1'", "EVENT = HERE / 'DenseTNT-sec2-r1'"),
    ("require(len(wants) == 2 and all(", "require(len(wants) == len(SRCS) and all("),
    ("    text += \"printf 'RESP '\\nbase64 -w0 \\\"$F0\\\"\\nprintf ' '\\nbase64 -w0 \\\"$F1\\\"\\nprintf '\\\\n'\\n\"",
     "    text += (\"printf 'RESP '\\n\" + \"printf ' '\\n\".join('base64 -w0 \"$F%d\"\\n' % i for i in range(len(SRCS)))\n"
     "             + \"printf '\\\\n'\\n\")"),
    ("    require(len(parts) == 2)", "    require(len(parts) == len(SRCS))"),
    ("'deepdt_acl'", "'sec2dt_acl'"),
    ("        if len(argv) == 3 and argv[0] == 'offline':\n            _, data = prepare(argv[1:3])",
     "        if len(argv) == 4 and argv[0] == 'offline':\n            _, data = prepare(argv[1:4])"),
    ("        if len(argv) == 4 and argv[0] == 'live':\n            acl, data = prepare(argv[1:3])\n"
     "            require(sha(data) == argv[3])",
     "        if len(argv) == 5 and argv[0] == 'live':\n            acl, data = prepare(argv[1:4])\n"
     "            require(sha(data) == argv[4])"),
    ("            return custody(acl, data, argv[1:3])", "            return custody(acl, data, argv[1:4])"),
]
for a, b in rep:
    n = s.count(a)
    print('REPL', n, a[:60].replace('\n', '|'))
    if n != 1:
        raise SystemExit('STOP replacement count')
    s = s.replace(a, b)
with open(p, 'w', encoding='utf-8', newline='\n') as f:
    f.write(s)
print('WROTE', len(s.encode('utf-8')))
