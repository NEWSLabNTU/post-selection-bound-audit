from pathlib import Path
p = Path(__file__).resolve().parents[1] / 'cand/r6/body.md'
t = p.read_text('utf-8')
old = '{{S tail08/ocert07_r4/verify_order.py}}'
assert t.count(old) == 1
p.write_text(t.replace(old, '{{L tail08/ocert07_r4/verify_order.py | O-5  shard fields, dtypes and shapes as in the formal shard}}'), 'utf-8', newline='\n')
