"""Edit of my own draft make_lists_expected.py before its first run: argument 'lists' stops after the lists; existing lists must be equal."""
from pathlib import Path
p = Path(__file__).resolve().parent / 'make_lists_expected.py'; s = p.read_bytes().decode()
for a, b in (("import hashlib, json, re, shutil\n", "import hashlib, json, re, sys\n"),
             ("H = Path(__file__).resolve().parents[1]; CP", "def put(p, b):\n    if p.exists():\n        assert p.read_bytes() == b, p\n    else:\n        p.open('xb').write(b)\n\n\nH = Path(__file__).resolve().parents[1]; CP"),
             ("(H / f'lists/{n}.txt').open('xb').write(b)", "put(H / f'lists/{n}.txt', b)"),
             ("(H / f'lists/b_{i}.txt').open('xb').write(''.join(w + '\\n' for w in sorted(p, key=wins.index)).encode())", "put(H / f'lists/b_{i}.txt', ''.join(w + '\\n' for w in sorted(p, key=wins.index)).encode())"),
             ("files = {f'{d}/{p.name}'", "if sys.argv[1:] == ['lists']:\n    print('lists', fw, load); sys.exit(0)\nfiles = {f'{d}/{p.name}'"),
             ("Usage: python -B make_lists_expected.py\n", "Usage: python -B make_lists_expected.py [lists]\n")):
    assert s.count(a) == 1, a; s = s.replace(a, b)
p.write_bytes(s.encode()); print('ok')
