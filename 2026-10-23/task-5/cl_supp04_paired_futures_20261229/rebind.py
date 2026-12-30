from pathlib import Path
import difflib
root=Path(__file__).resolve().parent
(root/'records/b2').mkdir()
for src in ('paired','timing'):
    f=root/(src+'.py')
    lines=f.read_text('utf8')
    if src=='paired':
        updated=lines.replace('common(c,K,al,la,eng)','common_errors(c,K,al,la,eng)')
    else:
        updated=lines.replace('from paired import','from paired_b2 import').replace('paired.py','paired_b2.py').replace('timing.py','timing_b2.py').replace('timeplan.md','timeplan_b2.md').replace("REC/'timed.","REC/'b2/timed.")
    g=root/(src+'_b2.py')
    with g.open('x',encoding='utf8',newline='\n') as w:w.write(updated)
    print(''.join(difflib.unified_diff(lines.splitlines(True),updated.splitlines(True),f.name,g.name)))
