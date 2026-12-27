"""state25.py: a C that broke off by itself is no longer closed without a person. Usage: edit_state25.py <copy of state25.py>"""
import sys
from pathlib import Path

p = Path(sys.argv[1])
text = p.read_bytes().decode('utf-8')
for a, b in (
        ("  all_there  C refused by itself, died before the first state: closed without an order\n", "  all_there  C refused by itself, died before the first state: closed only with an order, C named as missing\n"),
        ("if case in ('c_pass', 'product'):\n", "if case in ('c_pass', 'all_there', 'product'):\n"),
        ("    if case == 'c_pass':\n        chain(0, 3, True, 3, ['C'], 'the_process_ended', ['stage_01'])\n",
         "    if case != 'product':\n        chain(0, 3, True, 3, ['C'], 'the_process_ended' if case == 'c_pass' else 'Refused', ['stage_01'])\n"),
        ("    chain(0, 3 if case == 'all_there' else 0, False, 3 if case == 'all_there' else 2, [], 'Refused' if case == 'all_there' else None,\n", "    chain(0, 0, False, 2, [], None,\n")):
    assert text.count(a) == 1, (text.count(a), a)
    text = text.replace(a, b)
p.write_bytes(text.encode('utf-8'))
print('done')
