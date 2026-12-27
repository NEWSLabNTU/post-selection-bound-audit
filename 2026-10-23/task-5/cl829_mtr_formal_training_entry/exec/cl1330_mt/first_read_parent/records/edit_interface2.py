"""INTERFACE.md, last section, after edit23. Usage: edit_interface2.py"""
from pathlib import Path
p = Path(__file__).resolve().parents[1] / 'INTERFACE.md'
t = p.read_text('utf-8')
a = """      STATE without HANDED: the parent starts `seed41 ... close`, which accepts and hands over and has no label source. Where the acceptance refuses or
      something is open, it takes root/orders/ORDER_<seed>_close.json = {seed, hold: digest of the last STATE, action: accept, by}.
"""
b = """      ACCESS without HANDED and the process gone: the parent starts `seed41 ... close`, which accepts and hands over and has no label source, if there is a
      STATE or a sealed F_product; otherwise attempt_consumed. Where records were sealed after the last STATE, or there is none, close first writes the next
      STATE from the sealed files (made: 'from the sealed files'; unlogged: files without their line in STORE_<seed>.jsonl; open: what is missing, C too).
      Where something is open or unlogged, or the acceptance refuses, it takes root/orders/ORDER_<seed>_close.json = {seed, hold: digest of the last STATE,
      action: accept, by}. While the process of the seed lives, the parent says seed_is_running and starts nothing.
"""
assert t.count(a) == 1
p.write_text(t.replace(a, b), 'utf-8', newline='\n')
print('ok')
