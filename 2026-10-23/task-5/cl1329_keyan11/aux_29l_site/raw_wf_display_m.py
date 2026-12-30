from pathlib import Path
R=Path(__file__).resolve().parent/'records'
for name in ['wf01_display_stop.txt','wf01_display_source.txt']:
    print(name)
    print((R/name).read_text(encoding='utf-8'),end='')
