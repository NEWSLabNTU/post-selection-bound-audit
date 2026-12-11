"""Print the first smoke CLI refusal and the bound entry's accepted mode declaration."""

from pathlib import Path


ROOT = Path(__file__).resolve().parent
raw = ROOT / 'records/reference_smoke_a/remote.txt'
print('FIRST_RAW_OUTPUT', raw)
print(raw.read_text(encoding='utf-8'))
for number, line in enumerate((ROOT / 'entry_r2/train_entry.py').read_text(encoding='utf-8').splitlines(), 1):
    if "--mode" in line and 'choices' in line:
        print('ENTRY_MODE_DECLARATION', number, line)
