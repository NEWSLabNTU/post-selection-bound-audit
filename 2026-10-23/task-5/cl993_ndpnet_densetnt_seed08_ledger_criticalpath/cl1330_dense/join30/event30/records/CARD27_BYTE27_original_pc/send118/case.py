"""Purely local diagnostic on preserved text. Not an execution gate."""
from pathlib import Path
import re
x=Path(__file__).resolve().parent
r=x/'records'
original=(r/'diagnose_local.txt').read_text(encoding='utf-8-sig').splitlines()
with (r/'case.txt').open('x',encoding='utf8') as out:
    def report(s):print(s,file=out,flush=True);print(s)
    fields=original[0].split()
    for i,k in enumerate(('script','plan')):
        fmt,old=fields[i].split('=')
        raw=original[1+2*i].split()[-1]
        exact=old==raw
        valid=bool(re.fullmatch('[0-9A-F]{64}',old)) and bool(re.fullmatch('[0-9a-f]{64}',raw))
        eq=valid and bytes.fromhex(old)==bytes.fromhex(raw)
        report(f'{k} text equal expected False observed {exact}, prior upper current lower expected True observed {valid}, digest bytes equal expected True observed {eq}')
    other=(x.parent/'records/review_card.pre').read_text(encoding='utf-8-sig').strip()
    caps=bool(re.fullmatch('script=[0-9A-F]{64} plan=[0-9A-F]{64}',other))
    report(f'review_card prior formatting only expected uppercase observed {caps}')
    report('No change to any comparison or saved evidence. Stop stands.')
