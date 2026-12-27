from pathlib import Path
p = Path(__file__).resolve().parents[1] / 'tools/toy_cause.py'
s = p.read_text(encoding='utf-8')
a = "    M = __import__(prog.stem)\n"
assert s.count(a) == 1
s = s.replace(a, a + "    torch.set_num_threads = lambda n: None              # the stand-in model runs on the CPU, where the thread count changes last bits; its ledgers were made with one thread (on 118 the model runs on the card)\n")
p.write_bytes(s.encode())
