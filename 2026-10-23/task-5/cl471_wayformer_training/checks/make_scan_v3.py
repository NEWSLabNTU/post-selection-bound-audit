import pathlib
h = pathlib.Path(__file__).resolve().parent
s = (h / 'scan_commands_v1.py').read_text(encoding='utf-8')
bad = chr(92) + 'b?' + chr(92) + 's[12]'
assert s.count(bad) == 1
with open(h / 'scan_commands_v3.py', 'x', encoding='utf-8', newline='\n') as f:
    f.write(s.replace(bad, chr(92) + 's[12]'))
