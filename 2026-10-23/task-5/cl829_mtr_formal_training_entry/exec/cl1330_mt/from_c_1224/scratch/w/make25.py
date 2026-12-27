from pathlib import Path
R = Path('D:/Codex/2026-10-23/task-5/cl829_mtr_formal_training_entry/exec/cl1330_mt/first_read_parent/records')


def made(old, new, *pairs):
    t = (R / old).read_text('utf-8')
    for a, b in pairs:
        assert t.count(a) == 1, (old, t.count(a), a[:80])
        t = t.replace(a, b)
    (R / new).write_text(t, 'utf-8', newline='\n')


made('edit25.py', 'edit25.py',
 ("""        if pin and got.get(arm) != pin:
            got[arm] = pin
            if seen.get(arm, (None, None))[1] != pin and arm not in changed:
                changed = sorted(changed + [arm])
""", """        if pin:
            got[arm] = pin
            changed = sorted(set(changed) - {arm} | ({arm} if seen.get(arm, (None, None))[1] != pin else set()))
"""))
made('state24.py', 'state25.py',
 ("  noC        the journal of C and all states gone: an order, C named as missing, the joint step goes on\n",
  "  noC        the journal of C and all states gone: an order, C named; its tables go on, for the digest stands in the header of C_product\n"
  "  noF        the journal of F gone, no state: the same; the joint tables are written, their acceptance refuses\n"
  "  statekey   a letter of a name in the last STATE differs: passed over by name, an order, all goes on\n"
  "  digit      a digit of the digest of F_product in the last STATE differs: the same\n"
  "  logline    a letter of one line of the log differs, all states whole: closed without an order\n"
  "  stages     a second stage that died just behind F_product (made by copying): the first one is used, only C is missing\n"
  "  mount      the folder of the spare disk itself not there: the parent says where to look; it is back: closed without an order\n"),
 ("After state23.py, for edit24. Usage: state24.py", "After state24.py, for edit25. Usage: state25.py"),
 ("journal=([], ['die_at_handed']), noC=([], ['die_at_handed']),\n",
  "journal=([], ['die_at_handed']), noC=([], ['die_at_handed']),\n"
  "                    noF=([], ['die_at_note']), statekey=([], ['die_at_handed']), digit=([], ['die_at_handed']), logline=([], ['die_at_handed']), stages=([], ['die_in_C']),\n"
  "                    mount=(['write:F_endpoint:4'], ['die_at_handed']),\n"),
 ("if case in ('spare', 'gone', 'noroot'):\n", "if case in ('spare', 'gone', 'noroot', 'mount'):\n"),
 ("journal=2, noC=2).get(case, 1)", "journal=2, noC=2, noF=0, statekey=2, digit=2, logline=2, stages=0, mount=4).get(case, 1)"),
 ("    check('no journal of C, no state: not without a person, C named', (entry()[0], last_word(), J(states()[-1])['open'], handed.exists()), (10, 'acceptance_refused', ['C'], False))\n",
  "    check('no journal of C, no state: not without a person, C named', (entry()[0], last_word(), J(states()[-1])['open'], J(states()[-1])['changed'], handed.exists()), (10, 'acceptance_refused', [], ['C'], False))\n"),
 ("    chain(0, 1, True, 3, ['C'], None, ['stage_01'])     # 3 = complete for F, C of a passing seed not there",
  """    chain(0, 1, True, 2, [], None, ['stage_01'])
elif case == 'noF':
    shutil.move(str(root / 'records_20261006/stage_01/F'), str(here / 'F'))
    check('no journal of F, no state: not without a person, F named', (entry()[0], last_word(), J(states()[-1])['open'], J(states()[-1])['changed'], handed.exists()), (10, 'acceptance_refused', [], ['F'], False))
    order()
    chain(1, 1, True, 1, [], None, ['stage_01'])
elif case in ('statekey', 'digit'):
    p, live = states()[-1], J(states()[0])['handed']['receipts']
    was = p.read_bytes()
    if case == 'statekey':
        p.write_bytes(was.replace(b'"receipts"', b'"receiptz"'))
    else:
        d = live['F_product'].encode()
        p.write_bytes(was.replace(d, d[:-1] + (b'0' if d[-1:] != b'0' else b'1')))
    check('one letter differs', p.read_bytes() != was, True)
    check('that STATE is passed over by name, nothing else is wrong', (entry()[0], last_word(), J(states()[-1])['passed_over'], J(states()[-1])['open'], J(states()[-1])['changed'], handed.exists()),
          (10, 'acceptance_refused', [p.name], [], [], False))
    order()
    chain(0, 0, True, 2, [], None, ['stage_01'])
    check('the digests are those the live process gave', J(handed)['handed']['receipts'] == live, True)
elif case == 'logline':
    p = admin / 'STORE_20261006.jsonl'
    was = p.read_bytes()
    p.write_bytes(was.replace(b'"event"', b'"evenu"', 1))
    check('one letter differs', p.read_bytes() != was, True)
    chain(0, 0, False, 2, [], None, ['stage_01'])
elif case == 'stages':
    one, two, log = root / 'records_20261006/stage_01', root / 'records_20261006/stage_02', admin / 'STORE_20261006.jsonl'
    two.mkdir(mode=0o700)
    for k in ('F', 'F_product'):
        shutil.copyfile(one / k, two / k)
        with open(log, 'ab') as f:
            f.write(next(x for x in log.read_bytes().splitlines(True) if b'"arm":"%s"' % k.encode() in x))
    check('only C is missing', (entry()[0], last_word(), J(states()[-1])['open'], J(states()[-1])['changed'], [Path(f).name for f in J(states()[-1])['folders']]), (10, 'acceptance_refused', ['C'], [], ['stage_01']))
    order()
    chain(0, 3, True, 3, ['C'], 'the_process_ended', ['stage_01'])
elif case == 'mount':
    shutil.move(str(here / 'spare'), str(here / 'away'))
    code, _, said = entry()
    check('the disk is not there: the parent says where to look', (code, said[-1]['category'], 'is the disk there?' in said[-1].get('look', ''), handed.exists()), (10, 'folder_absent', True, False))
    shutil.move(str(here / 'away'), str(here / 'spare'))
    chain(0, 0, False, 2, [], None, ['stage_01', 'finish_01', 'finish_02'])"""),
)
