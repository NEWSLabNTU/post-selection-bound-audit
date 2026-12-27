"""After the gate's first refusal (labelling only): full digests go into TABLE_DIGESTS_01.txt, copied by script from the record; the text shows 12 digits."""
import re
from pathlib import Path
H = Path(__file__).resolve().parent; rec = (H.parents[1] / 'n0_entry/records/cl1148_collect_01').read_text(encoding='utf-8')
rows = re.findall(r'^([0-9a-f]{64}  (?:C_TRAIN|RECORDS)_\S+)$', rec, re.M); assert len(rows) == 18
lst = re.search(r'^PRED files 600 list sha256 ([0-9a-f]{64})$', rec, re.M).group(1)
(H / 'TABLE_DIGESTS_01.txt').open('xb').write(('118:/mnt/renegade/thsxw/cl1148_ctrain/full_v1/tables, copied by script from n0_entry/records/cl1148_collect_01\n' + '\n'.join(rows) + f'\n{lst}  list of the 600 prediction files\n').encode())
p = H / 'template.md'; t = p.read_text(encoding='utf-8'); n = len(re.findall(r'[0-9a-f]{64}', t)); t = re.sub(r'([0-9a-f]{12})[0-9a-f]{52}', r'\1…', t)
a = '文件在 118 的 `/mnt/renegade/thsxw/cl1148_ctrain/full_v1/tables`，只读 [C32]。'; assert t.count(a) == 1; t = t.replace(a, a + '完整摘要连同六份逐记录数组的，在 `cl1148_ctrain\\final\\TABLE_DIGESTS_01.txt` [C33]。')
p.write_bytes(t.encode()); m = H / 'make_delivery.py'; s = m.read_text(encoding='utf-8')
for x, y in (("assert f'{dig[n]} [C{20 + i}]' in body, n", "assert f'{dig[n][:12]}… [C{20 + i}]' in body, n"), ("c += [out('C32',", "c += [sha('C33', B + r'cl1148_ctrain\\final\\TABLE_DIGESTS_01.txt'), out('C32',")): assert s.count(x) == 1, x; s = s.replace(x, y)
m.write_bytes(s.encode()); print('digests shortened', n)
