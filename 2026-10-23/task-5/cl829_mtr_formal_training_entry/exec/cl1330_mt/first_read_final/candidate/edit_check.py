"""Makes candidate/check43.py out of rehearsal/draft_check42.py: the candidate in place of the draft, the lock file and a made-up ruling read byte for byte,
the filled release made by fill_ruling43.py itself, and the period tried at its ends. Every text has to stand there once."""
from pathlib import Path
here = Path(__file__).resolve().parent
t = (here.parent / 'rehearsal/draft_check42.py').read_text('utf-8')
R = [
 ("DRAFT = R / 'RELEASE_DRAFT_MTR_WOMD_20261224.json'", "DRAFT = R / 'RELEASE_CANDIDATE_MTR_WOMD_20261224.json'\nFILLED, RULING = (Path(x) for x in sys.argv[1:3])       # what fill_ruling43.py wrote from a made-up ruling, and that ruling"),
 ("LOCAL = {draft['registration']['page']['path']: PAGE,", "LOCK = T5 / 'cl_mainline_mtr_first_read_20261224/SCIENCE_LOCK_RELEASE_MTR_WOMD_FIRST_READ_20261224.md'\nLOCAL = {draft['science_lock']['path']: LOCK, json.loads(FILLED.read_bytes())['owner_ruling']['path']: RULING, draft['registration']['page']['path']: PAGE,"),
 ("NOW = 1798100000 * 10 ** 9\n", "FROM, TO = (json.loads(FILLED.read_bytes())[k] for k in ('valid_from_ns', 'expires_ns'))\nNOW = FROM + 3600 * 10 ** 9\n"),
 ("full = fill(draft)\nprint('\\nfilled with dummies ->', run(full))\nprint('evaluated with the bytes on this PC:', len(asked['evaluated']), '(80 code files + page + signature = 82)')",
  "full = json.loads(FILLED.read_bytes())\nprint('\\nfilled by fill_ruling43.py with a made-up ruling ->', run(full))\nprint('evaluated with the bytes on this PC:', len(asked['evaluated']), '(80 code files + page + signature + lock + made-up ruling = 84)')\nprint('hours of the period:', (TO - FROM) / 3.6e12)\nfor name, at in (('one ns before it', FROM - 1), ('its first ns', FROM), ('its last ns', TO - 1), ('the ns it ends', TO)):\n    print('   at %-16s %s' % (name, run(full, now_ns=at)))\nrun(full)"),
 ("print('\\nthe draft as it is ->', run(draft))", "print('\\nthe candidate as it is ->', run(draft))"),
 ("change('one of the six open again'", "change('lock digest changed', 'refused: file_digest', lambda d: d['science_lock'].update(sha256='ab' * 32))\nchange('ruling digest changed', 'refused: file_digest', lambda d: d['owner_ruling'].update(sha256='ab' * 32))\nchange('one of the open fields open again'"),
 ("(R / 'RELEASE_DRAFT_OPEN_FIELDS_20261224.txt')", "(R / 'RELEASE_CANDIDATE_OPEN_FIELDS_20261224.txt')"),
]
bad = [a[:50] for a, _ in R if t.count(a) != 1]
print('wrong', bad)
if not bad:
    for a, b in R:
        t = t.replace(a, b)
    with open(here / 'check43.py', 'x', encoding='utf-8', newline='\n') as f:
        f.write(t)
    print('written')
