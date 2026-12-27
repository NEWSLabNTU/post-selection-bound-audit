"""v2: the console file has \\r\\r\\n line ends (text mode over CRLF output); read it with plain line ends. Nothing else changes."""
from pathlib import Path
p = Path(__file__).with_name('seg1_numbers.py')
s = p.read_bytes().decode()
for old, new in (("a = (D / 'records/OBSERVE_SEG1X_console.txt').read_text(encoding='utf-8')", "a = re.sub(r'\\r*\\n', '\\n', (D / 'records/OBSERVE_SEG1X_console.txt').read_bytes().decode('utf-8'))"),
                 ("b = Path(sys.argv[1]).read_text(encoding='utf-8')", "b = re.sub(r'\\r*\\n', '\\n', Path(sys.argv[1]).read_bytes().decode('utf-8'))")):
    assert s.count(old) == 1
    s = s.replace(old, new)
p.write_bytes(s.encode())
