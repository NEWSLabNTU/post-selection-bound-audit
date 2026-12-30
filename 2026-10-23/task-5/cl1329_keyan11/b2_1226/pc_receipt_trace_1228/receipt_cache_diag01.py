from pathlib import Path
here=Path(__file__).parent
for n in ['receipt_trace28','receipt_trace28.txt']:
    p=here/'records'/n
    print(p.name,p.exists())
    if p.exists():print(*p.read_text('utf-8-sig').splitlines()[-6:],sep='\n')
