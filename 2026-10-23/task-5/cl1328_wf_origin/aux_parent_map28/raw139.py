from pathlib import Path
d=Path(__file__).resolve().parent
with (d/'records/raw139.txt').open('x',encoding='utf8',newline='\n') as f:
    print((d/'read139.ps1').read_text(encoding='utf8'),file=f,end='')
    print((d/'records/read139_first.txt').read_text(encoding='utf8'),file=f,end='')
