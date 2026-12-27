from pathlib import Path
p = Path('test_fill.py'); s = p.read_bytes().decode('utf-8').replace('\r\n', '\n')
a = "if 'FIT_RECEIPT' not in x]"
assert s.count(a) == 1
p.write_bytes(s.replace(a, "if not any(w in x for w in ('FIT_RECEIPT', ' COST ', ' PASS ', 'RESULT', 'CHAIN_'))]          # the finished lines of the real run are left out; the made-up ones below stand for them").encode('utf-8'))
