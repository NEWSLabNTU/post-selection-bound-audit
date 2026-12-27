"""Writes joinx_r2.py from joinx.py (2cbc8fd3, sent once as ssh_log #10572, HOLD schema) by exact replacements, each
of which must match exactly once. Changes, all own-program repairs (research 11, 2026-12-22):
  * the window list is read as the registered writer leaves it in seed.json: main_candidate_CL1318.private() pops
    'scenes' into actions.jsonl before writing seed.json, and align() checks [s['id'] for s in scenes] ==
    [w for w, ok in census if ok]; r1 read docs[0]['scenes'] (absent) and stopped before the registered function;
  * new attempt names (extraction -joinx-r2, folder _joinx_r2); the r1 folder is named in the record, not touched;
  * a generic error now reports the step it happened in (schema.<step>), so a stop names where it was;
  * census entries, ok flags and the derived list are checked before use.
usage (from T5): make_joinx_r2.py   (writes join_supp/joinx_r2.py once; refuses if it exists)"""
import hashlib
from pathlib import Path

HERE = Path(__file__).resolve().parent
SRC = HERE / 'joinx.py'
OUT = HERE / 'joinx_r2.py'
PIN = '2cbc8fd3c73cc8816e87ecdb826becee0b2785ae429520e936b3473ecbe58c9c'

EDITS = [
    # header
    ('''(owner order ORDER_OWNER_DENSE_T1_JOIN_20261222.md, research 11). No execution on import.
''',
     '''(owner order ORDER_OWNER_DENSE_T1_JOIN_20261222.md, research 11). No execution on import.
Version r2 of joinx.py (2cbc8fd3, sent once as ssh_log #10572: HOLD schema after the code copy and NOTE.json, before
the registered function; the window list was read from seed.json 'scenes', which the registered writer
main_candidate_CL1318.private() moves to actions.jsonl; seed.json keeps it as census, [window, ok] in order, and
align() checked [s['id'] for s in scenes] == [w for w, ok in census if ok] in the original run). r2 reads the list
from census, writes to a new folder _joinx_r2 and names the r1 folder in its record (r1 left as it is).
'''),
    ('''     taken only from the three seed.json: each seed's projection product (seed, donor_sha, projection), the window
     list (the ids of the scenes, checked equal across seeds and against ordered_ids_sha256) and the passers
     (gate.pass); no matrix is rebuilt, nothing is drawn, fitted or tuned;''',
     '''     taken only from the three seed.json: each seed's projection product (seed, donor_sha, projection), the window
     list (census windows with ok true, in census order, checked equal across seeds and against
     ordered_ids_sha256) and the passers (gate.pass); no matrix is rebuilt, nothing is drawn, fitted or tuned;'''),
    ("ID = ATTEMPT + '-joinx-r1'\n", "ID = ATTEMPT + '-joinx-r2'\n"),
    ("SUPP = '/home/thsxw/womd_recv_v1/DenseTNT_CL1330_T1_joinx_r1'\n",
     "SUPP = '/home/thsxw/womd_recv_v1/DenseTNT_CL1330_T1_joinx_r2'\n"
     "PREVIOUS = dict(folder='/home/thsxw/womd_recv_v1/DenseTNT_CL1330_T1_joinx_r1', extraction=ATTEMPT + '-joinx-r1',\n"
     "                program_sha256='2cbc8fd3c73cc8816e87ecdb826becee0b2785ae429520e936b3473ecbe58c9c',\n"
     "                outcome='held (schema) after the code copy and NOTE.json, before the registered function: the '\n"
     "                        'window list was read from seed.json scenes, which the registered writer moves to '\n"
     "                        'actions.jsonl; left as it is')\n"),
    # step names for generic errors
    ('''class Hold(Exception):
    pass
''',
     '''class Hold(Exception):
    pass


STEPS = ('start', 'read', 'summary', 'code', 'copy', 'note', 'load', 'inputs', 'site', 'result', 'record', 'output')
STEP = ['start']


def step(name):
    STEP[0] = name
'''),
    # census-based window list
    ('''def inputs(P, docs):
    # The lines of projected.joint() before site(): roster, order digest, shared bootstrap record, passers.
    C = P.C
    need(tuple(d['seed'] for d in docs) == tuple(C.SEEDS), 'roster')
    ids = [row['id'] for row in docs[0]['scenes']]
    need(len(ids) > C.SUPPRESS_AT and len(set(ids)) == len(ids) and all(type(w) is str for w in ids), 'roster')
    for d in docs:
        need(d['model'] == 'DenseTNT' and [row['id'] for row in d['scenes']] == ids, 'roster')''',
     '''def windows(d):
    # seed.json keeps the window list as census ([window, ok] in scoring order); the scenes rows, moved to
    # actions.jsonl by the registered writer, are exactly the ok windows in that order (align(), "joint windows").
    c = d.get('census')
    need(type(c) is list and 0 < len(c) <= 10 ** 6, 'roster')
    for x in c:
        need(type(x) is list and len(x) == 2 and type(x[0]) is str and 0 < len(x[0]) <= 256 and type(x[1]) is bool,
             'roster')
    return [w for w, ok in c if ok]


def inputs(P, docs):
    # The lines of projected.joint() before site(): roster, order digest, shared bootstrap record, passers.
    C = P.C
    need(tuple(d['seed'] for d in docs) == tuple(C.SEEDS), 'roster')
    ids = windows(docs[0])
    need(len(ids) > C.SUPPRESS_AT and len(set(ids)) == len(ids) and all(type(w) is str for w in ids), 'roster')
    for d in docs:
        need(d['model'] == 'DenseTNT' and canon(d['census']) == canon(docs[0]['census']) and windows(d) == ids,
             'roster')'''),
    # steps inside project()
    ('''    pin(cfg, 'config')
    need(sha(add) == ADD_SHA, 'addendum')
    j_raw = read('restricted/joint.json')''',
     '''    pin(cfg, 'config')
    need(sha(add) == ADD_SHA, 'addendum')
    step('read')
    j_raw = read('restricted/joint.json')'''),
    ('''    stats = {s: summary(d, s) for s, d in zip(SEEDS, docs)}
    data = tree()
    supp = place(data, add)''',
     '''    step('summary')
    stats = {s: summary(d, s) for s, d in zip(SEEDS, docs)}
    step('code')
    data = tree()
    step('copy')
    supp = place(data, add)
    step('note')'''),
    ("""                  used='each seed.json: seed, donor_sha, projection; the scenes ids as the window list; gate.pass',""",
     """                  used='each seed.json: seed, donor_sha, projection; census windows with ok true (in order) as the '
                       'window list, checked equal across seeds and against ordered_ids_sha256; gate.pass',
                  previous=PREVIOUS,"""),
    ('''    P = load(supp)
    products, ids, passing = inputs(P, docs)
    del docs
    result = P.site('DenseTNT', products, ids, passing)
    try:''',
     '''    step('load')
    P = load(supp)
    step('inputs')
    products, ids, passing = inputs(P, docs)
    del docs
    step('site')
    result = P.site('DenseTNT', products, ids, passing)
    step('result')
    try:'''),
    ('''    proj = projection(result)
    record.update(''',
     '''    proj = projection(result)
    step('record')
    record.update('''),
    # run(): name the step of a generic error
    ('''        data = project(read, fp, cfg, add, binding, version)
        need(read.seen == set(ALLOWED), 'path')''',
     '''        data = project(read, fp, cfg, add, binding, version)
        step('output')
        need(read.seen == set(ALLOWED), 'path')'''),
    ('''    except Exception:
        pass
    else:
        sys.stdout.buffer.write(b'JOIN ' + out + b'\\n')''',
     '''    except Exception:
        field = 'schema.' + STEP[0]
    else:
        sys.stdout.buffer.write(b'JOIN ' + out + b'\\n')'''),
    ("""         'result.analysis_status', 'result.site', 'result.seeds', 'result.sentence', 'output'}
""",
     """         'result.analysis_status', 'result.site', 'result.seeds', 'result.sentence', 'output'}
    s.update('schema.' + x for x in STEPS)
"""),
]


def main():
    src = SRC.read_bytes()
    assert hashlib.sha256(src).hexdigest() == PIN
    text = src.decode('utf8')
    for old, new in EDITS:
        assert text.count(old) == 1, old[:80]
        text = text.replace(old, new)
    with OUT.open('xb') as w:
        w.write(text.encode('utf8'))
    print('joinx_r2.py', hashlib.sha256(text.encode('utf8')).hexdigest(), len(text.encode('utf8')))


main()
