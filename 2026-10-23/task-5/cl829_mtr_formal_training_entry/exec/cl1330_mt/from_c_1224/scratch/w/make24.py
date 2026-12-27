from pathlib import Path
R = Path('D:/Codex/2026-10-23/task-5/cl829_mtr_formal_training_entry/exec/cl1330_mt/first_read_parent/records')


def made(old, new, *pairs):
    t = (R / old).read_text('utf-8')
    for a, b in pairs:
        assert t.count(a) == 1, (t.count(a), a[:80])
        t = t.replace(a, b)
    (R / new).write_text(t, 'utf-8', newline='\n')


e = R / 'edit24.py'
t = e.read_text('utf-8')
a = "change('seed41.py',\n"
assert t.count(a) == 1 and 'import sha256' not in t
e.write_text(t.replace(a, a + " (\"import time\\n\", \"import time\\nfrom hashlib import sha256\\n\"),\n"), 'utf-8', newline='\n')
made('hooks23.py', 'hooks24.py',
 ("  die_at_note         gone when the first state would be written\n", "  die_at_note         gone when the first state would be written\n  die_at_handed       gone when the hand-over would be written, all states on disk\n"),
 ("    if 'die_at_note' in mine or 'memory' in mine:\n", "    if 'die_at_note' in mine or 'memory' in mine or 'die_at_handed' in mine:\n"),
 ("            if Path(path).name.startswith('STATE') and not hit:\n", "            if Path(path).name.startswith('HANDED' if 'die_at_handed' in mine else 'STATE') and not hit:\n"),
)
made('state23.py', 'state24.py',
 ("  changed    a byte of a sealed record differs: refused; a cut line in the log: passed over; a record without its line: an order\n",
  "  changed    a byte of a sealed record differs: an order; a cut line in the log: passed over; a record without its line: an order\n"
  "  damaged    died before HANDED; F_product damaged: refused for good; F_endpoint damaged: an order, the other tables go on\n"
  "  journal    died before HANDED; the journal of F damaged: an order; the joint step does not need it\n"
  "  gone       a record on the spare disk, the disk is not there: said, no hand-over; the disk is back: closed without an order\n"
  "  noroot     everything but F and C on the spare disk, which is not there: refused by name; the disk is back: closed without an order\n"
  "  back       died while C was read, a record away and back again: C is still named as missing\n"
  "  noC        the journal of C and all states gone: an order, C named as missing, the joint step goes on\n"),
 ("Usage: state23.py", "After state23.py, for edit24. Usage: state24.py"),
 ("import json\nimport os\n", "import json\nimport os\nimport shutil\n"),
 ("                    changed=(['ends_stream'], ['die_after_finish:1']))[case]",
  "                    changed=(['ends_stream'], ['die_after_finish:1']), damaged=([], ['die_at_handed']), journal=([], ['die_at_handed']), noC=([], ['die_at_handed']),\n"
  "                    gone=(['write:F_endpoint:4'], ['die_at_handed']), noroot=(['root_records'], ['die_after_finish:2']), back=([], ['die_in_C']))[case]"),
 ("'hooks23.py'", "'hooks24.py'"),
 ("if case == 'spare':\n", "if case in ('spare', 'gone', 'noroot'):\n"),
 ("def order():\n", "def flip(p):\n    b = p.read_bytes()\n    p.write_bytes(b[:-1] + bytes([b[-1] ^ 1]))\n\n\n"
                    "def last_said():\n    return json.loads(sorted(admin.glob('20261006_*.out'))[-1].read_bytes().splitlines()[-2])\n\n\ndef order():\n"),
 ("    there = {p.name: H(p.read_bytes()) for f in x['folders'] for p in Path(f).iterdir() if '.' not in p.name}\n    return there == x['handed']['receipts']\n",
  "    there = {p.name: H(p.read_bytes()) for f in x['folders'] for p in Path(f).iterdir() if '.' not in p.name}\n"
  "    other = sorted(k for k in there.keys() | x['handed']['receipts'].keys() if there.get(k) != x['handed']['receipts'].get(k))\n    return other == x.get('changed', [])\n"),
 ("dict(c_pass=0, all_there=0, spare=2).get(case, 1), False))", "dict(c_pass=0, all_there=0, spare=2, back=0, noroot=2, gone=3).get(case, 1), False))"),
 ("""    p.write_bytes(was[:-1] + bytes([was[-1] ^ 1]))
    check('one byte of a sealed record differs: refused, no state is made', (entry()[0], last_word(), len(states()), handed.exists()), (10, 'records_changed', 1, False))
    p.write_bytes(was)
""", """    flip(p)
    check('one byte of a sealed record differs: not without a person, named', (entry()[0], last_word(), J(states()[-1])['changed'], len(states()), handed.exists()), (10, 'acceptance_refused', ['F_endpoint_2'], 2, False))
    p.write_bytes(was)
"""),
 ("else:\n    chain(0, 3 if case == 'all_there'", """elif case == 'damaged':
    stage, live = root / 'records_20261006/stage_01', J(states()[-1])['handed']['receipts']
    flip(stage / 'F_product')
    check('F_product damaged: refused, no state is made', (entry()[0], last_word(), len(states()), handed.exists()), (10, 'records_changed', 1, False))
    flip(stage / 'F_product')
    flip(stage / 'F_endpoint')
    check('F_endpoint damaged: not without a person, named', (entry()[0], last_word(), J(states()[-1])['changed'], J(states()[-1])['open'], handed.exists()), (10, 'acceptance_refused', ['F_endpoint'], [], False))
    order()
    chain(1, 1, True, 1, [], None, ['stage_01'])
    check('the digests are those the live process gave', J(handed)['handed']['receipts'] == live, True)
elif case == 'journal':
    flip(root / 'records_20261006/stage_01/F')
    check('F damaged: not without a person, named', (entry()[0], last_word(), J(states()[-1])['changed'], J(states()[-1])['open'], handed.exists()), (10, 'acceptance_refused', ['F'], [], False))
    order()
    chain(0, 1, True, 2, [], None, ['stage_01'])
elif case in ('gone', 'noroot'):
    disk = here / 'spare' / case / 'records_20261006' if (here / 'spare' / case).exists() else here / 'spare/records_20261006'
    shutil.move(str(disk), str(here / 'away'))
    code = entry()[0]
    if case == 'gone':
        check('the disk is not there: said, named', (code, last_word(), last_said()['state'][:28], J(states()[-1])['changed'], J(states()[-1])['open'], handed.exists()),
              (10, 'acceptance_refused', 'the spare disk is not there:', ['F_endpoint_5'], [], False))
    else:
        check('the disk is not there: said', (code, last_word(), len(states()), handed.exists()), (10, 'spare_disk_absent', 2, False))
    shutil.move(str(here / 'away'), str(disk))
    chain(0, 0, False, 2, [], None, J(states()[-1])['folders'] and [Path(f).name for f in J(states()[0 if case == 'noroot' else -1])['folders']] + (['finish_02'] if case == 'noroot' else []))
elif case == 'back':
    p = root / 'records_20261006/stage_01/F_endpoint'
    shutil.move(str(p), str(here / 'F_endpoint'))
    check('a record away: named beside C', (entry()[0], last_word(), J(states()[-1])['open'], handed.exists()), (10, 'acceptance_refused', ['F_endpoint', 'C'], False))
    shutil.move(str(here / 'F_endpoint'), str(p))
    check('it is back: C is still named', (entry()[0], last_word(), J(states()[-1])['open'], J(states()[-1])['changed'], handed.exists()), (10, 'acceptance_refused', ['C'], [], False))
    order()
    chain(0, 3, True, 3, ['C'], 'the_process_ended', ['stage_01'])
elif case == 'noC':
    for p in [root / 'records_20261006/stage_01/C', *states()]:
        shutil.move(str(p), str(here / p.name))
    check('no journal of C, no state: not without a person, C named', (entry()[0], last_word(), J(states()[-1])['open'], handed.exists()), (10, 'acceptance_refused', ['C'], False))
    order()
    chain(1, 1, True, 1, ['C'], None, ['stage_01'])
else:
    chain(0, 3 if case == 'all_there'"""),
)
