"""Write receive_b2_dt.py from deep_1225/sec4/dt_custody/receive_sec4_dt.py (db233792...) by exact text replacements
(research 11, 2026-12-26; PC only, new file only).  Each replacement must match exactly once.
usage: python -I -B make_receive_b2.py"""
import hashlib
from pathlib import Path

HERE = Path(__file__).resolve().parent
SRC = HERE.parents[1] / 'deep_1225/sec4/dt_custody/receive_sec4_dt.py'
raw = SRC.read_bytes()
assert hashlib.sha256(raw).hexdigest() == 'db2337929d808fef1aecb44f1f2c14cea4e53d6fa0dfb67356fb60311c037ffa'
t = raw.decode('utf-8')
REP = [
    ('"""PC custody for the DenseTNT lines of section 4 (note f5477f2b), one fetch (research 11, 2026-12-25).\n'
     'Copy of resp/dt_custody/receive_resp_dt.py with',
     '"""PC custody for the DenseTNT files of batch 2 (research 11, 2026-12-26): kind null = the geometric null model\n'
     'summary (b2_null_run_01.py bb38b712..., /home/thsxw/cl1329_b2_01/null01/out/densetnt/null_summary.json, event\n'
     'b2_1226/dt_custody/DenseTNT-b2null-r1, response check: JSON with model DenseTNT); kind sec2 = the second-note\n'
     'section-2 lines (b2_sec2_01.py 91014508..., /home/thsxw/cl1329_b2_01/sec2run01/out/densetnt/b2sec2_densetnt.txt,\n'
     'event b2_1226/dt_custody/DenseTNT-b2sec2-r1, response check: UTF-8 text whose every line starts with a section-2\n'
     'tag and names DenseTNT).  Order file ORDER_TONGCHOU_B2_B3_SCHEDULE_20261226.md; module key b2dt_acl; T = parents[2].\n'
     'Written from deep_1225/sec4/dt_custody/receive_sec4_dt.py (db233792...) by make_receive_b2.py; that file was a\n'
     'copy of resp/dt_custody/receive_resp_dt.py with'),
    ('usage: python -I -B cl1329_keyan11/deep_1225/sec4/dt_custody/receive_sec4_dt.py offline <file sha256>\n'
     '       python -I -B cl1329_keyan11/deep_1225/sec4/dt_custody/receive_sec4_dt.py live <file sha256> <request sha256>"""',
     'usage: python -I -B cl1329_keyan11/b2_1226/dt_custody/receive_b2_dt.py offline <null|sec2> <file sha256>\n'
     '       python -I -B cl1329_keyan11/b2_1226/dt_custody/receive_b2_dt.py live <null|sec2> <file sha256> <request sha256>"""'),
    ("T = HERE.parents[3]", "T = HERE.parents[2]"),
    ("ORDER = T / 'cl1329_keyan11/ORDER_TONGCHOU_SEC4_SCHEDULE_V5_20261225.md'",
     "ORDER = T / 'cl1329_keyan11/ORDER_TONGCHOU_B2_B3_SCHEDULE_20261226.md'"),
    ("SRC = '/home/thsxw/cl1329_sec4_01/out/densetnt/sec4_densetnt.txt'\nEVENT = HERE / 'DenseTNT-sec4-r1'\n",
     "KINDS = {'null': ('/home/thsxw/cl1329_b2_01/null01/out/densetnt/null_summary.json', 'DenseTNT-b2null-r1',\n"
     "                  'null_summary.json'),\n"
     "         'sec2': ('/home/thsxw/cl1329_b2_01/sec2run01/out/densetnt/b2sec2_densetnt.txt', 'DenseTNT-b2sec2-r1',\n"
     "                  'b2sec2_densetnt.txt')}\nSRC = EVENT = NAME = KIND = None\n"),
    ("    lines = raw.decode('utf-8').split('\\n')\n"
     "    require(lines[-1] == '' and len(lines) >= 2)\n"
     "    tags = ('S0_CELL ', 'S1_PROP ', 'S1_H ', 'S1_B ', 'S1_ARM ', 'S2_CHECK ', 'S2_SEL ', 'S3_OOF ', 'S5_RATE ',\n"
     "            'S4_MENU ', 'S4_PAIR ', 'S4_COMMON ')\n"
     "    require(all(x.startswith(tags) and 'DenseTNT' in x for x in lines[:-1]))\n",
     "    if KIND == 'null':\n"
     "        require(json.loads(raw.decode('utf-8'))['model'] == 'DenseTNT')\n"
     "        return raw\n"
     "    lines = raw.decode('utf-8').split('\\n')\n"
     "    require(lines[-1] == '' and len(lines) >= 2)\n"
     "    tags = ('DA_CHECK ', 'DA ', 'KS_MODEL ', 'KS_DIST ', 'KS_PAIR ', 'KS_PAIR_DIST ', 'CK_PAIR ', 'CK_PAIR_FULL ',\n"
     "            'CK_SET ')\n"
     "    require(all(x.startswith(tags) and 'DenseTNT' in x for x in lines[:-1]))\n"),
    ("    acl = load(ORIG / 'owner_only.py', 'sec4dt_acl', ACL)", "    acl = load(ORIG / 'owner_only.py', 'b2dt_acl', ACL)"),
    ("    put(acl, EVENT / 'sec4_densetnt.txt', raw)", "    put(acl, EVENT / NAME, raw)"),
    ("def main(argv):\n    try:\n        if len(argv) == 2 and argv[0] == 'offline':\n"
     "            _, data = prepare(argv[1])\n",
     "def main(argv):\n    global SRC, EVENT, NAME, KIND\n    try:\n        require(len(argv) >= 2 and argv[1] in KINDS)\n"
     "        KIND = argv[1]\n        SRC, ev, NAME = KINDS[KIND]\n        EVENT = HERE / ev\n        argv = [argv[0]] + argv[2:]\n"
     "        if len(argv) == 2 and argv[0] == 'offline':\n"
     "            _, data = prepare(argv[1])\n"),
]
for a, b in REP:
    assert t.count(a) == 1, a[:60]
    t = t.replace(a, b)
out = HERE / 'receive_b2_dt.py'
with open(out, 'xb') as f:
    f.write(t.encode('utf-8'))
print('WROTE', out.name, hashlib.sha256(out.read_bytes()).hexdigest(), len(t))
