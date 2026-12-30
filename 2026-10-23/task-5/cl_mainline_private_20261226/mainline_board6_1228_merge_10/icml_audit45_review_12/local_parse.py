from pathlib import Path
root=Path(__file__).parent
print((root/'cg_and_donor.py').read_text(encoding='utf-8').splitlines()[23])
print((root/'records'/'cg_and_donor.txt').read_text(encoding='utf-8-sig'))