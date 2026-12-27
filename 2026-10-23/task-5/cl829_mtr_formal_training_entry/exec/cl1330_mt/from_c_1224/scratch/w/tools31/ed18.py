from pathlib import Path
R = Path('D:/Codex/2026-10-23/task-5/cl829_mtr_formal_training_entry/exec/cl1330_mt/first_read_parent/records')
def change(name, *pairs):
    t = (R / name).read_text('utf-8')
    for a, b in pairs:
        assert t.count(a) == 1, a
        t = t.replace(a, b)
    (R / name).write_text(t, 'utf-8', newline='\n')
change('hooks18.py', ('until_flag: the endpoint table raises until <flag> exists; die_flag: the acceptance ends the process once <flag> exists."""',
                      'until_flag: the endpoint table raises until <flag> exists, and the acceptance ends the process once it does; die_in_finish: the process is gone\nwhen the second finish() begins."""'),
       ("    return out\n", "    if 'die_in_finish' in mine:\n        import staged_r10\n        right_finish, left = staged_r10.finish, [2]\n\n        def finish(*x, **k):\n            left[0] -= 1\n"
                          "            if not left[0]:\n                os._exit(9)\n            return right_finish(*x, **k)\n        staged_r10.finish = finish\n    return out\n"))
change('state18.py', ("  no_product   F_product cannot be written: 'accept' must not be offered.\n",
                      "  no_product   F_product cannot be written: 'accept' must not be offered, nor taken for the closing.\n"
                      "  gap          an analysis of 06 never succeeds and the process dies in its second finish(): a person can still let 06 through.\n"),
       ("no_product=(['write:F_product:999'], [], ['end']))[case]", "no_product=(['write:F_product:999'], [], ['end']), gap=(['lasting'], ['die_in_finish'], []))[case]"),
       ("admin = root / 'admin'\n", "admin = root / 'admin'\n\n\ndef let_through():\n    st = sorted(admin.glob('STATE_20261006_*.json'))[-1]\n"
        "    (root / 'orders/ORDER_20261006_close.json').write_bytes(wire(dict(seed=20261006, hold=H(st.read_bytes()), action='accept', by='rehearsal')))\n    p = entry()\n    p.wait()\n    return p.returncode\n\n\n"),
       ("    p = entry()\n    p.wait()\n    check('the same line: the closing refuses, 07 is not started', (p.returncode,", "    check('the same line, with a right order for the closing: refused, 07 is not started', (let_through(),"),
       ("else:\n    states =", "elif case == 'gap':\n    check('nobody was asked; the process died', (seen, p.returncode, (admin / 'HANDED_20261006.json').exists()), ([], 9, False))\n"
        "    p = entry()\n    p.wait()\n    check('without an order the closing refuses', (p.returncode, (admin / 'HANDED_20261006.json').exists()), (10, False))\n"
        "    rc = let_through()\n    x = J(admin / 'HANDED_20261006.json')\n"
        "    check('with it 06 is closed, 07 and 08 follow, the joint step names what is missing', (rc, x['acceptance'], x['judged'] != 'none', x['open'], len(list(admin.glob('HANDED_*.json')))), (1, 1, True, ['F_endpoint'], 3))\n"
        "    check('label files opened, each once', (len(note.read_text().splitlines()), len(set(note.read_text().splitlines()))), (6, 6))\n"
        "else:\n    states ="))
print('ok')
