from pathlib import Path
p = Path(__file__).resolve().parents[1] / 'make_delivery.py'; s = p.read_text(encoding='utf-8')
for a, b in [("BYTES_WRITTEN 1799484783$')", "BYTES_WRITTEN 1799484783$', 2)"), (r"reads outside \[\] ', 2)", r"reads outside \[\] ', 4)"), (r"SINCE_START 0 \[\]$')", r"SINCE_START 0 \[\]$', 2)")]:
    assert s.count(a) == 1, a; s = s.replace(a, b)
p.write_bytes(s.encode()); print('edited 3')
