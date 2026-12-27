from pathlib import Path
p=Path(__file__).resolve().parent/'records'/'sources_ndp01.txt'
for line in p.read_bytes().splitlines():
    if line.startswith(b'C13044 '):
        print(repr(line))
