from pathlib import Path
print(repr((Path(__file__).resolve().parent/'records/outer.txt').read_bytes()))
