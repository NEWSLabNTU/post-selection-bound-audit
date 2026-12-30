"""E: only print original lines 1..12 of the already saved local tool output and their origin.
Wrong alias used once after transitioning from independent to once28. No value comparison
or gate rerun. All preceding independent previews succeeded and do not need to be repeated.
- Read-NumberedText "$tr/records/doc_delta.txt" 1 12
+ Read-NumberedText "$ind/records/doc_delta.txt" 1 12
"""
from pathlib import Path
d=Path(__file__).resolve().parent
with (d/'records/view_e_after.txt').open('x',encoding='utf8',newline='\n') as o:
    print(__doc__,file=o)
    for i,line in enumerate((d.parent/'independent/records/doc_delta.txt').read_text(encoding='utf8').splitlines()[:12],1):
        print(i,line,file=o)
