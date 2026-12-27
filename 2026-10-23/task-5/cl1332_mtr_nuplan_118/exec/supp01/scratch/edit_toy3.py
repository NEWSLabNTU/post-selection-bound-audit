from pathlib import Path
p = Path(__file__).resolve().parents[1] / 'tools/toy_cause.py'
s = p.read_text(encoding='utf-8')
a = "    self.swap = ((self.kind == 0) | (self.kind == 2)) & ((x[:, 5, -1, 4].double().abs() * 1000).long() % 16 == 0)\n"
assert s.count(a) == 1
s = s.replace(a, "    self.swap = (self.kind != 1) & ((x[:, :, -1, 4].double() * 1000).long().sum(1) % 16 == 0)                # whole numbers, so the same row is hit in every packing\n")
p.write_bytes(s.encode())
