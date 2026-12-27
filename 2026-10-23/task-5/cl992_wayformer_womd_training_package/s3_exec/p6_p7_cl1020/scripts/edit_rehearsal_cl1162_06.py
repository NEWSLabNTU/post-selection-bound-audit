from pathlib import Path
f = Path('code/cl1162_rehearsal/rehearse_cl1162.py')
s = f.read_bytes().decode()
a = "f.read_text().replace(str(place), '<sets>')"
assert s.count(a) == 1
s = s.replace(a, "f.read_text().replace(str(data / 'sets/input_gates'), '<input gates>').replace(str(place), '<sets>')")
f.write_bytes(s.encode())
