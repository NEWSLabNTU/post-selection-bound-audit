from pathlib import Path
R=Path(__file__).resolve().parent/'records'
for name in ('excerpt_wh_first.js','excerpt_wh_first.txt'):
    print((R/name).read_text(encoding='utf-8'),end='')
print('audit_wh.txt occupied', (R/'audit_wh.txt').exists())
